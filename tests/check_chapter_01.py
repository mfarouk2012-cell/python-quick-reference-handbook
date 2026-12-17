"""Check the printed examples and small variations using only the standard library."""

from pathlib import Path
import platform
import subprocess
import sys
import tempfile


CHAPTER = Path(__file__).resolve().parents[1] / "chapter-01-python-fundamentals"


def check(name, case, *, args=(), stdin="", out="", status=0, err="", exception="",
          edits=(), exercise=None):
    """Run an isolated copy. Only that copy ever receives a practice edit."""
    try:
        source = (CHAPTER / name).read_text(encoding="utf-8") if exercise is None else exercise
        for before, after in edits:
            if source.count(before) != 1:
                raise ValueError(f"Expected to find {before!r} once in {name}")
            source = source.replace(before, after, 1)
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / name).write_text(source, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-I", "-B", name, *args],
                cwd=tmp, input=stdin, text=True, capture_output=True, timeout=10,
            )
    except (OSError, ValueError, subprocess.SubprocessError) as problem:
        print(f"FAIL  {name} | {case} | {problem}")
        return False

    if exception:
        last = result.stderr.rstrip().splitlines()[-1:] or [""]
        error_ok = last[0].partition(":")[0] == exception
    else:
        error_ok = result.stderr == err
    ok = result.returncode == status and result.stdout == out and error_ok
    print(f"{'PASS' if ok else 'FAIL'}  {name} | {case}")
    if not ok:
        print(f"  Expected exit {status}, stdout {out!r}, error {exception or err!r}")
        print(f"  Received exit {result.returncode}, stdout {result.stdout!r}, "
              f"stderr {result.stderr!r}")
    return ok


def cases():
    yield check("convert.py", "p. 9 | 20 C", out="68 F\n")
    for celsius, fahrenheit in [(0, 32), (-40, -40), (100, 212)]:
        yield check("convert.py", f"p. 9 | {celsius} C", out=f"{fahrenheit} F\n",
                    edits=[("celsius = 20", f"celsius = {celsius}")])

    yield check("trace.py", "p. 10 | printed script", out="Start\nItems: 12\n")
    last_line = 'print("Items:", boxes * 4)'
    yield check("trace.py", "p. 10 | missing closing parenthesis", status=1,
                exception="SyntaxError", edits=[(last_line, "print(boxes")])
    yield check("trace.py", "p. 10 | undefined name after Start", out="Start\n",
                status=1, exception="NameError", edits=[(last_line, "print(box)")])
    yield check("trace.py", "p. 10 | print the box count", out="Start\n3\n",
                edits=[(last_line, "print(boxes)")])

    # The reader creates test.py on page 12. It is not another printed script.
    yield check("test.py", "p. 12 | exercise without print", exercise="6 * 4\n")
    yield check("test.py", "p. 12 | exercise with print", exercise="print(6 * 4)\n",
                out="24\n")

    yield check("ship.py", "p. 13 | paid, in stock", out="Ship\n")
    for paid, stock in [(True, False), (False, True), (False, False)]:
        yield check("ship.py", f"p. 13 | paid={paid}, in_stock={stock}",
                    edits=[("paid = True", f"paid = {paid}"),
                           ("in_stock = True", f"in_stock = {stock}")])
    yield check("ship.py", "p. 13 | missing indentation", status=1,
                exception="IndentationError", edits=[("        print(", "    print(")])
    yield check("label.py", "p. 14 | hash inside the string", out="#3\n")

    # Piped input is not echoed. The terminal session in the book includes typing.
    prompts = "Quantity: Unit price: "
    yield check("order.py", "p. 15 | 3 items at 4", stdin="3\n4\n",
                out=prompts + "Total: 12\n")
    yield check("order.py", "p. 15 | zero items", stdin="0\n7\n",
                out=prompts + "Total: 0\n")
    yield check("order.py", "p. 15 | decimal quantity", stdin="3.5\n",
                out="Quantity: ", status=1, exception="ValueError")
    yield check("order.py", "p. 15 | invalid price", stdin="3\nfour\n",
                out=prompts, status=1, exception="ValueError")

    yield check("total.py", "p. 16 | 3 items at 4", args=("3", "4"), out="Total: 12\n")
    yield check("total.py", "p. 16 | zero price", args=("8", "0"), out="Total: 0\n")
    for args in [(), ("3",), ("3", "4", "5")]:
        yield check("total.py", f"p. 16 | {len(args)} arguments", args=args,
                    status=1, err="Usage: total.py QTY PRICE\n")
    for args in [("three", "4"), ("3", "4.5")]:
        yield check("total.py", f"p. 16 | invalid input {' '.join(args)}", args=args,
                    status=1, err="Enter whole numbers.\n")


def main():
    print("Python Quick Reference Handbook | Chapter 01 | Python Fundamentals")
    print(platform.python_implementation(), platform.python_version(), "on", platform.system())
    results = list(cases())
    print(f"\n{sum(results)}/{len(results)} checks passed.")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())

