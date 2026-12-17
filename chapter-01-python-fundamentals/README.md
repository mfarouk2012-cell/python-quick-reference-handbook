[Book index](../README.md)  ·  [Next chapter](../chapter-02-variables-data-types/README.md)

# 01 · Python Fundamentals

**Pages 9–16** · 6 named files · Installation, execution, syntax, input and output

This chapter uses the Python standard library.

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 1`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 9 | [convert.py](convert.py) | Python Fundamentals | `python3 convert.py` | `68 F` |
| 10 | [trace.py](trace.py) | How a script runs | `python3 trace.py` | `Start`<br>`Items: 12` |
| 13 | [ship.py](ship.py) | Syntax and indentation | `python3 ship.py` | `Ship` |
| 14 | [label.py](label.py) | Names, comments and style | `python3 label.py` | `#3` |
| 15 | [order.py](order.py) | Input and output | `python3 order.py` | Enter `3`, then `4` → `Total: 12` |
| 16 | [total.py](total.py) | Command-line arguments | `python3 total.py 3 4` | `Total: 12` |

### Two ways to get 24 · pp. 11–12

Check your version with `python3 --version`. In the Python prompt, type `6 * 4` and then `exit()`. In a separate practice folder, create your own `test.py` containing only `6 * 4`. Run `python3 test.py`. The file runs silently. Change the line to `print(6 * 4)` and try again. Leave out the prompt marks.

### Type a value or pass an argument · pp. 15–16

With `order.py`, type `3`, press Enter, type `4`, and press Enter again. The terminal echoes your input. With `total.py`, give both values on the command line.

| Try this | Expected message |
| --- | --- |
| `python3 total.py 3` | `Usage: total.py QTY PRICE` |
| `python3 total.py three 4` | `Enter whole numbers.` |

Both commands intentionally exit with an error. Entering `3.5` in `order.py` exposes the original `ValueError`. Page 16 shows how to provide a shorter message.
