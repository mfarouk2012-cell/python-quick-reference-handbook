[Book index](../README.md)  ·  [Previous chapter](../chapter-09-file-handling-data-import-export/README.md)  ·  [Next chapter](../chapter-11-advanced-python/README.md)

# 10 · Errors & Exceptions

**Pages 125–132** · 8 named files · Tracebacks, handling, raising, validation

This chapter uses the Python standard library.

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 10`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 125 | [pack_count.py](pack_count.py) | Errors & Exceptions | `python3 pack_count.py` | `Full boxes 1`<br>`Boxes needed 2` |
| 126 | [share.py](share.py) | Read a traceback | `python3 share.py` | Expected `ZeroDivisionError` |
| 127 | [integer_cases.py](integer_cases.py) | Identify the exception | `python3 integer_cases.py` | `4`<br>`ValueError`<br>`TypeError` |
| 128 | [attempts.py](attempts.py) | Choose a recovery path | `python3 attempts.py` | `Quantity 4`<br>`Attempt complete`<br>`Enter a number`<br>`Attempt complete` |
| 129 | [catalog_price.py](catalog_price.py) | Let an exception travel | `python3 catalog_price.py` | `Missing code pad`<br>`Choose another code` |
| 130 | [quantity.py](quantity.py) | Validate a quantity | `python3 quantity.py` | `4`<br>`Use 1 to 999` |
| 131 | [read_qty.py](read_qty.py) | Keep the original cause | `python3 read_qty.py` | `Invalid qty`<br>`ValueError` |
| 132 | [report_title.py](report_title.py) | When is a default safe? | `python3 report_title.py` | `Orders`<br>`Daily orders` |

### Read the error before fixing it · p. 126

[share.py](share.py) deliberately divides by zero. A nonzero exit with `ZeroDivisionError` is the correct outcome. Follow the traceback from line 7 to line 5 and then to line 2. Replace `share(12, 0)` with `share(12, 3)` in a separate copy to get `4.0`.

Keep [quantity.py](quantity.py) and [read_qty.py](read_qty.py) together for pages 130–131. The second script imports the first file’s validator and shows the original cause of a new exception.
