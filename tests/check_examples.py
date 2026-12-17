"""Check the examples in temporary directories. No installs or network access."""

import argparse
import csv
import json
import os
from pathlib import Path
import platform
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import venv
import xml.etree.ElementTree as ET
import zipfile


ROOT = Path(__file__).resolve().parents[1]
INDEX = Path(__file__).with_name("examples.json")
COUNTS = (6, 12, 14, 18, 14, 14, 12, 6, 16, 8, 13, 10, 12)
SUPPORT = {7: ["units/__init__.py", "requirements.txt"],
           9: ["data/notes.txt", "orders.csv"]}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def same(label, got, expected):
    if got != expected:
        raise AssertionError(f"{label}: expected {expected!r}, got {got!r}")


def prepare(work, case, catalog):
    """Only copy the examples for this chapter. Leave previous outputs behind."""
    chapter = case["chapter"]
    source = ROOT / Path(case["path"]).parts[0]
    names = [Path(c["path"]).relative_to(source.name) for c in catalog
             if c["chapter"] == chapter]
    for relative in names + SUPPORT.get(chapter, []):
        target = work / relative
        target.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(source / relative, target)


def launch(python, args, cwd, text="", status=0):
    env = {key: value for key, value in os.environ.items()
           if not key.upper().startswith(("PYTHON", "PYTEST_"))}
    env.update(PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHON_COLORS="0",
               PYTHONDONTWRITEBYTECODE="1", PYTEST_DISABLE_PLUGIN_AUTOLOAD="1",
               MPLBACKEND="Agg", MPLCONFIGDIR=str(cwd / ".mpl"),
               OPENBLAS_NUM_THREADS="1", NO_COLOR="1")
    result = subprocess.run([python, "-B", "-s", *args], cwd=cwd, env=env,
                            input=text, text=True, capture_output=True,
                            timeout=60, encoding="utf-8", errors="replace")
    require(result.returncode == status,
            f"expected exit {status}, got {result.returncode}\n"
            f"{result.stdout[-900:]}\n{result.stderr[-900:]}")
    return result.stdout, result.stderr


def check_written_files(page, folder):
    def read(name):
        return (folder / name).read_text(encoding="utf-8")

    def records(name):
        with (folder / name).open(encoding="utf-8", newline="") as stream:
            return list(csv.reader(stream))

    def cell(name):
        with zipfile.ZipFile(folder / name) as book:
            same("workbook integrity", book.testzip(), None)
            sheet = ET.fromstring(book.read("xl/worksheets/sheet1.xml"))
            return int(sheet.find(".//{*}c[@r='B2']/{*}v").text)

    if page == 104:
        data = (folder / "orders.png").read_bytes()
        same("PNG header", data[:8], b"\x89PNG\r\n\x1a\n")
        width, height = struct.unpack(">II", data[16:24])
        require(width == 1800 and height in (652, 653), f"unexpected image {width}x{height}")
        require(data.endswith(b"IEND\xaeB\x60\x82"), "incomplete PNG")
    elif page == 110:
        same("saved status", read("status.txt"), "packed")
    elif page == 111:
        same("appended log", read("log.txt"), "packed\nsent\n")
    elif page == 112:
        same("encoded text", (folder / "word.txt").read_bytes(), "café\r\n".encode())
    elif page == 113:
        same("days", read("days.txt"), "Day\nMon\nTue\nWed\n")
    elif page == 114:
        same("quantities", (folder / "qty.txt").read_bytes(), b"2\n4\n6\n")
    elif page == 115:
        same("cart", records("cart.csv"), [["item", "qty"], ["Tea, mint", "2"]])
    elif page == 116:
        same("items", records("items.csv"), [["item", "qty"], ["a,b", "2"], ["pen", "4"]])
    elif page == 118:
        same("order", json.loads(read("order.json")), {"shop": "Café", "counts": [2, 4]})
    elif page in (119, 120):
        same("stock before the update", cell("stock.xlsx"), 4)
        if page == 120:
            same("updated copy", cell("counted.xlsx"), 6)
    elif page == 124:
        same("accepted orders", json.loads(read("orders.json")),
             [{"item": "pen", "qty": 4}, {"item": "clip", "qty": 2}])


def exercise(case, folder, python, clean_python):
    script = Path(case["path"]).relative_to(Path(case["path"]).parts[0])
    name, kind = script.as_posix(), case.get("mode", "script")
    page = case["page"]
    if kind in ("venv", "probe"):
        python = clean_python
    if case.get("setup"):
        same("prepare stock", launch(python, [case["setup"]], folder), ("Pen 4\n", ""))
    if kind == "unittest":
        output, errors = launch(python, ["-m", "unittest", script.stem], folder)
        same("stdout", output, "")
        pattern = rf"Ran {case['count']} tests? in .+"
        require(re.search(pattern, errors) and errors.strip().endswith("OK"), errors)
    elif kind == "pytest":
        output, errors = launch(python, ["-m", "pytest", "-q", name], folder)
        same("stderr", errors, "")
        require(re.search(rf"\b{case['count']} passed\b", output), output)
    elif kind == "traceback":
        output, errors = launch(python, [name], folder, status=1)
        same("stdout", output, "")
        frames = r'File "[^"]*share\.py", line (\d+), in ([^\n]+)'
        same("traceback frames", re.findall(frames, errors), re.findall(frames, case["traceback"]))
        same("exception", errors.splitlines()[-1], case["traceback"].splitlines()[-1])
    else:
        output, errors = launch(python, [name, *case.get("args", [])],
                                folder, case.get("stdin", ""))
        same("stdout", output, case["stdout"])
        same("stderr", errors, case.get("stderr", ""))
        if kind == "module":
            same("empty initializer", (folder / "units/__init__.py").read_bytes(), b"")
            expression = "from units.length import to_cm; print(to_cm(1.5))"
            same("import and call", launch(python, ["-c", expression], folder), ("150.0\n", ""))
        if kind == "debug":
            commands = "break 3\ncontinue\np count, stop\nnext\np labels\nquit\n"
            output, errors = launch(python, ["-m", "pdb", name], folder, commands)
            require("(3, 3)" in output and "[1, 2]" in output and "***" not in output,
                    f"pdb session failed\n{output}\n{errors}")
    check_written_files(page, folder)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chapter", type=int, choices=range(1, 14),
                        help="Check a single chapter, for example --chapter 9.")
    parser.add_argument("--core-only", action="store_true",
                        help="Explicitly exclude seven files that use third-party packages.")
    parser.add_argument("--data-python", metavar="PATH", default=sys.executable,
                        help="Optional second Python executable for pages 103 and 104.")
    args = parser.parse_args()
    data_python = os.path.abspath(shutil.which(args.data_python) or args.data_python)
    catalog = json.loads(INDEX.read_text(encoding="utf-8"))
    same("unique paths", len({case["path"] for case in catalog}), 155)
    same("chapter counts", tuple(sum(c["chapter"] == n for c in catalog)
                                 for n in range(1, 14)), COUNTS)
    selected = [c for c in catalog if args.chapter in (None, c["chapter"])]
    run = [c for c in selected if not (args.core_only and c.get("packages"))]
    print("Python Quick Reference Handbook | Chapter examples")
    print(platform.python_implementation(), platform.python_version(), "on", platform.system())
    if any(c["page"] in (103, 104) for c in run):
        print("Pages 103 and 104:", subprocess.check_output(
            [data_python, "--version"], text=True, timeout=10).strip())
    failures = 0
    with tempfile.TemporaryDirectory(prefix="handbook-") as temp:
        cache = Path(temp)
        clean_python = None
        if any(c.get("mode") in ("probe", "venv") for c in run):
            venv.create(cache / "clean", with_pip=False)
            clean_python = cache / "clean" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        for case in run:
            page = case["page"]
            label = f"{case['chapter']:02d} | p. {page:3d} | {case['path'].split('/', 1)[1]}"
            python = data_python if page in (103, 104) else sys.executable
            try:
                with tempfile.TemporaryDirectory(dir=cache) as tmp:
                    folder = Path(tmp)
                    prepare(folder, case, catalog)
                    exercise(case, folder, python, clean_python)
            except Exception as problem:
                failures += 1
                print(f"FAIL  {label}\n{problem}")
                if case.get("packages"):
                    print("  Environment used by the book:", " ".join(case["packages"]))
            else:
                print(f"PASS  {label}")
    print(f"\n{len(run) - failures}/{len(run)} files passed. "
          f"{failures} failed. {len(selected) - len(run)} excluded by request.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

