# Python Quick Reference Handbook

*Illustrated Code Examples, Essential Concepts, Cheat Sheets, and Interview Questions*

**Mohamed Farouk** · Code Simplified Quick Reference Library · Book 01

[![Chapter tests on main](https://github.com/mfarouk2012-cell/python-quick-reference-handbook/actions/workflows/test-chapters.yml/badge.svg?branch=main&event=push)](https://github.com/mfarouk2012-cell/python-quick-reference-handbook/actions/workflows/test-chapters.yml)
[![Latest release](https://img.shields.io/github/v/release/mfarouk2012-cell/python-quick-reference-handbook?label=release&labelColor=132C48&color=08776F)](https://github.com/mfarouk2012-cell/python-quick-reference-handbook/releases/latest)
[![Python 3.13 and 3.12 setup](https://img.shields.io/badge/Python-3.13%20%7C%203.12-245B9C?logo=python&logoColor=white&labelColor=132C48)](SETUP.md)
[![Code Examples License v1.0](https://img.shields.io/badge/license-Code%20Examples%20v1.0-07575B?labelColor=132C48)](LICENSE.md)

This companion follows the English paperback, pages 9–168. Its 13 chapter folders contain 155 named Python files. Each chapter guide pairs the printed page and topic with a command and the expected result.

[![Download all 13 chapters as a ZIP file (v1.0.1)](https://img.shields.io/badge/Download%20examples-ZIP%20v1.0.1-08776F?style=for-the-badge&logo=github&labelColor=132C48)](https://github.com/mfarouk2012-cell/python-quick-reference-handbook/archive/refs/tags/v1.0.1.zip)

Use Python 3.13 for most examples and Python 3.12 for the table and chart on pages 103–104. See the [setup guide](SETUP.md) for dependencies.

**Using the examples.** You may adapt individual examples in your own software, including paid client projects. For free lessons, show individual examples with credit to Mohamed Farouk, the book title and a link to the official repository. Ask for written permission before republishing or selling the collection. Read the [Code Examples License](LICENSE.md) for the full terms.

## Start with one example

Extract the ZIP. Open a terminal in the folder containing this README. Run the first example on Linux or macOS with the following commands.

```sh
cd chapter-01-python-fundamentals
python3 convert.py
cd ..
```

On Windows with the Python launcher, use these commands.

```powershell
cd chapter-01-python-fundamentals
py -3 convert.py
cd ..
```

The output is `68 F`. In a practice copy of [convert.py](chapter-01-python-fundamentals/convert.py), change `celsius = 20` to `celsius = 0`. The result should now be `32 F`.

## Find your page

Open [EXAMPLES.csv](EXAMPLES.csv) in a spreadsheet to filter the 155 files by chapter, page, topic or dependency. Run each command from the chapter folder in its row.

| Chapter | Guide and examples | Pages | Files |
| ---: | --- | ---: | ---: |
| 01 | [Python Fundamentals](chapter-01-python-fundamentals/README.md) | 9–16 | 6 |
| 02 | [Variables & Data Types](chapter-02-variables-data-types/README.md) | 17–28 | 12 |
| 03 | [Operators & Control Flow](chapter-03-operators-control-flow/README.md) | 29–42 | 14 |
| 04 | [Collections](chapter-04-collections/README.md) | 43–60 | 18 |
| 05 | [Functions](chapter-05-functions/README.md) | 61–74 | 14 |
| 06 | [Object-Oriented Programming](chapter-06-object-oriented-programming/README.md) | 75–88 | 14 |
| 07 | [Modules, Packages & Libraries](chapter-07-modules-packages-libraries/README.md) | 89–100 | 12 |
| 08 | [Python Libraries at a Glance](chapter-08-python-libraries-at-a-glance/README.md) | 101–108 | 6 |
| 09 | [File Handling & Data Import/Export](chapter-09-file-handling-data-import-export/README.md) | 109–124 | 16 |
| 10 | [Errors & Exceptions](chapter-10-errors-exceptions/README.md) | 125–132 | 8 |
| 11 | [Advanced Python](chapter-11-advanced-python/README.md) | 133–146 | 13 |
| 12 | [Debugging & Testing](chapter-12-debugging-testing/README.md) | 147–156 | 10 |
| 13 | [Cheat Sheets & Interview Q&A](chapter-13-cheat-sheets-interview-qa/README.md) | 157–168 | 12 |
| | **Total** | **9–168** | **155** |

## Run a check without installing packages

Use Python 3.13 with the standard library and virtual environment support. The following commands run from this folder. On Windows with the launcher, replace `python3` with `py -3`.

```sh
python3 tests/check_examples.py --core-only
python3 tests/check_examples.py --chapter 4
```

The first command checks 148 files and explicitly leaves out the seven that need third-party packages. The second checks all 18 examples in Collections. Each run uses temporary folders. The checker leaves your example files alone.

For all 155 files, follow [Setup and dependencies](SETUP.md). See [recorded results](TEST_RESULTS.txt) for the tested combinations. The [Chapter 1 practice checks](tests/check_chapter_01.py) include 27 cases that you can rerun with `python3 tests/check_chapter_01.py`.

## What to expect

- **Linked examples.** Keep each chapter folder intact. Start in the folder named in its guide. For example, [Chapter 9](chapter-09-file-handling-data-import-export/README.md) uses the workbook from page 119 again on page 120.
- **Files you create.** Start each file-writing exercise in a fresh copy. Several scripts refuse to replace an existing file.
- **Intentional errors.** [Page 126](chapter-10-errors-exceptions/share.py) demonstrates a traceback. [Page 148](chapter-12-debugging-testing/bin_labels.py) shows an off-by-one error for you to investigate.
- **Counting the files.** The 155 names come from the book’s named Python code blocks. The empty package initializer, data files, dependency lists, test tools, and the page 12 exercise are separate. The short fragments in comparison tables are explained on the printed pages.
