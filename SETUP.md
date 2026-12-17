[Book index](README.md)

# Setup and dependencies

The examples were checked on Linux. Most use CPython 3.13.5. The data table and chart on pages 103–104 use CPython 3.12.16. Choose the setup that matches what you want to run. Use a Python installation with venv and pip support.

## Standard library only

From the folder containing this file, run `python3 tests/check_examples.py --core-only`. With the Windows launcher, use `py -3 tests/check_examples.py --core-only`. The checker creates a clean, temporary environment without pip for pages 96 and 100. It never changes your installed packages.

## All 155 files

The commands below use two fresh environments to reproduce the book’s split between Python versions. Package installation needs access to the requested packages. The checks themselves run offline. Use a different folder name if one of these environments already exists.

### Linux or macOS

```sh
python3.13 -m venv .book
python3.12 -m venv .data
.book/bin/python -m pip install -r requirements.txt
.data/bin/python -m pip install -r chapter-08-python-libraries-at-a-glance/requirements.txt
.book/bin/python -m pip check
.data/bin/python -m pip check
.book/bin/python tests/check_examples.py --data-python .data/bin/python
```

### Windows with the Python launcher

```powershell
py -3.13 -m venv .book
py -3.12 -m venv .data
.\.book\Scripts\python.exe -m pip install -r requirements.txt
.\.data\Scripts\python.exe -m pip install -r chapter-08-python-libraries-at-a-glance\requirements.txt
.\.book\Scripts\python.exe -m pip check
.\.data\Scripts\python.exe -m pip check
.\.book\Scripts\python.exe tests\check_examples.py --data-python .\.data\Scripts\python.exe
```

A successful run ends with `155/155 files passed. 0 failed. 0 excluded by request.`

If you already have all six dependencies in one environment, the checker also accepts a single interpreter. Run `python tests/check_examples.py` in that environment. To focus on one chapter, add `--chapter 9`, for example.

## Seven files that use third-party packages

| Page | File | Direct dependency used in the recorded run |
| ---: | --- | --- |
| 98 | [lexer.py](chapter-07-modules-packages-libraries/lexer.py) | Pygments 2.19.1 |
| 103 | [order_counts.py](chapter-08-python-libraries-at-a-glance/order_counts.py) | NumPy 2.3.5 and pandas 2.2.3 |
| 104 | [bars.py](chapter-08-python-libraries-at-a-glance/bars.py) | Matplotlib 3.10.8 |
| 119 | [read_stock.py](chapter-09-file-handling-data-import-export/read_stock.py) | openpyxl 3.1.5 |
| 120 | [count_stock.py](chapter-09-file-handling-data-import-export/count_stock.py) | openpyxl 3.1.5 |
| 151 | [test_orders.py](chapter-12-debugging-testing/test_orders.py) | pytest 8.4.2 |
| 156 | [check_version.py](chapter-12-debugging-testing/check_version.py) | pytest 8.4.2 |

Each of these chapters has its own requirements file. The [main requirements](requirements.txt) cover chapters 7, 9 and 12. The [data requirements](chapter-08-python-libraries-at-a-glance/requirements.txt) cover chapter 8. These files record direct dependencies. Their own dependencies are resolved by pip. Different versions may change printed version numbers.

## Understanding a failed check

- **File already exists.** The manual exercise may have created a file on a previous run. Use another fresh practice copy. The automated checker uses a new temporary folder per example.
- **Import failed.** First check the current directory and the Python executable. Keep the neighboring files in the same chapter together. Install the chapter requirements in the environment you use to run the script.
- **Page 100 prints True.** That environment already contains Pygments. A clean environment gives the printed `False`. There is no need to uninstall anything from your normal environment.
- **A deliberate error appears.** Check the chapter guide. The runner expects the specific error and the relevant traceback frames on page 126.

The recorded tests ran on Linux. The Windows and macOS instructions are provided for readers and were not executed on those platforms.
