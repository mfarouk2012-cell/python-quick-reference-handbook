[Book index](../README.md)  ·  [Previous chapter](../chapter-06-object-oriented-programming/README.md)  ·  [Next chapter](../chapter-08-python-libraries-at-a-glance/README.md)

# 07 · Modules, Packages & Libraries

**Pages 89–100** · 12 named files · Imports, reusable modules, pip, venv, dependencies

Pages 98 use third-party packages. See [setup](../SETUP.md) and [requirements.txt](requirements.txt).

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 7`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 89 | [subject.py](subject.py) | Modules, Packages & Libraries | `python3 subject.py` | `New order`<br>`email.message` |
| 90 | [sum_check.py](sum_check.py) | Who calls your code? | `python3 sum_check.py` | `1 True` |
| 91 | [roots.py](roots.py) | Choose an import form | `python3 roots.py` | `9.0`<br>`False`<br>`True` |
| 92 | [math_names.py](math_names.py) | Keep names separate | `python3 math_names.py` | `4.0`<br>`9`<br>`4.0` |
| 93 | [converter.py](converter.py) | Make a reusable module | `python3 converter.py` | `300` |
| 93 | [use.py](use.py) | Make a reusable module | `python3 use.py` | `200` |
| 94 | [units/length.py](units/length.py) | Build a small package | `python3 measure.py` | Imported by `measure.py` |
| 94 | [measure.py](measure.py) | Build a small package | `python3 measure.py` | `150.0` |
| 95 | [locate.py](locate.py) | Which file wins? | `python3 locate.py` | `fractions.py`<br>`False` |
| 96 | [where.py](where.py) | Create a virtual environment | `python3 where.py` | `True` in a virtual environment |
| 98 | [lexer.py](lexer.py) | Install a package with pip | `python3 lexer.py` | `2.19.1`<br>`Python` |
| 100 | [probe.py](probe.py) | Fix a missing import | `python3 probe.py` | `False` in a clean environment |

### Keep the projects together

- **Page 93.** Run [converter.py](converter.py) and [use.py](use.py) separately. Importing `converter` does not run its guarded print call.
- **Page 94.** Keep [measure.py](measure.py) beside the `units` directory. Its empty [__init__.py](units/__init__.py) and [length.py](units/length.py) form the package. Running `length.py` alone is silent.
- **Page 95.** Use [locate.py](locate.py) in this directory. A local `fractions.py` would shadow the standard library. Use a separate scratch directory for that experiment.

### Test a clean environment · pp. 96–100

Use a fresh, disposable environment for this exercise. In the chapter directory on Linux or macOS, try the following.

```sh
python3 -m venv .venv
.venv/bin/python where.py
.venv/bin/python probe.py
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python lexer.py
.venv/bin/python probe.py
```

With the Windows launcher, create it using `py -3.13 -m venv .venv` and replace `.venv/bin/python` with `.venv\Scripts\python.exe`. Before installation, `probe.py` prints `False`. After installing the [page 99 requirement](requirements.txt), it prints `True`. The book’s page 100 removal exercise belongs only in a disposable environment. The automated checker creates a clean environment without installing or removing packages.
