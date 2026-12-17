[Book index](../README.md)  ·  [Previous chapter](../chapter-11-advanced-python/README.md)  ·  [Next chapter](../chapter-13-cheat-sheets-interview-qa/README.md)

# 12 · Debugging & Testing

**Pages 147–156** · 10 named files · Reproduce, debug, test, log, refactor

Pages 151, 156 use third-party packages. See [setup](../SETUP.md) and [requirements.txt](requirements.txt).

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 12`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 147 | [missing_label.py](missing_label.py) | Debugging & Testing | `python3 missing_label.py` | `[1, 2] False`<br>`[1, 2, 3] True` |
| 148 | [bin_labels.py](bin_labels.py) | Pause with pdb | `python3 bin_labels.py` | `[1, 2]` before correction |
| 149 | [shop_cost.py](shop_cost.py) | Assertions and input | `python3 shop_cost.py` | `0`<br>`Invalid count` |
| 150 | [test_cost.py](test_cost.py) | Test with unittest | `python3 -m unittest test_cost` | 3 tests, `OK` |
| 151 | [test_orders.py](test_orders.py) | Test cases with pytest | `python3 -m pytest -q test_orders.py` | `4 passed` |
| 152 | [import_log.py](import_log.py) | Choose a log level | `python3 import_log.py` | `WARNING Skipped row 7` (stderr) |
| 153 | [test_log.py](test_log.py) | Check a log message | `python3 -m unittest test_log` | 1 test, `OK` |
| 154 | [sale_prices.py](sale_prices.py) | Refactor a discount | `python3 sale_prices.py` | `[1080, 765]`<br>`True` |
| 155 | [order_qty.py](order_qty.py) | Validate incoming data | `python3 order_qty.py` | `3` |
| 156 | [check_version.py](check_version.py) | Check a dependency | `python3 check_version.py` | `8.4.2` |

### Follow the debugger · p. 148

Run `python3 -m pdb bin_labels.py`. Enter each command on its own line at the debugger prompt.

```text
break 3
continue
p count, stop
next
p labels
quit
```

The first inspection shows `(3, 3)` and the next shows `[1, 2]`. In a practice copy, change `stop = count` to `stop = count + 1`. Repeat the session to see `(3, 4)` and `[1, 2, 3]`.

### Run the test files with their runners

Keep [shop_cost.py](shop_cost.py) beside [test_cost.py](test_cost.py) and [test_orders.py](test_orders.py). Run the commands in the table above instead of opening the test files directly. Install the [pytest requirement](requirements.txt) for pages 151 and 156. [test_log.py](test_log.py) uses the standard library. [import_log.py](import_log.py) writes its warning to standard error.

For the dependency check on page 156, run `python3 -m pip check`, then `python3 -m pytest -q test_orders.py` in the same environment.
