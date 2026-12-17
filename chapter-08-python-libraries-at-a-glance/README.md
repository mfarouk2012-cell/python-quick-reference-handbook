[Book index](../README.md)  ·  [Previous chapter](../chapter-07-modules-packages-libraries/README.md)  ·  [Next chapter](../chapter-09-file-handling-data-import-export/README.md)

# 08 · Python Libraries at a Glance

**Pages 101–108** · 6 named files · Standard library, data, web, automation and AI tools

Pages 103, 104 use third-party packages. See [setup](../SETUP.md) and [requirements.txt](requirements.txt).

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 8`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 101 | [daily.py](daily.py) | Python Libraries at a Glance | `python3 daily.py` | `12`<br>`4` |
| 102 | [report_day.py](report_day.py) | Check a dated filename | `python3 report_day.py` | `2024-02-29` |
| 103 | [order_counts.py](order_counts.py) | Arrays and tables | `python3 order_counts.py` | `4.0`<br>`12`<br>`4` |
| 104 | [bars.py](bars.py) | Plot the daily counts | `python3 bars.py` | Creates `orders.png` |
| 105 | [response.py](response.py) | Call an API or build one? | `python3 response.py` | `4` |
| 106 | [busy_days.py](busy_days.py) | Query a local database | `python3 busy_days.py` | `Tue 4`<br>`Wed 6` |

### Two data examples · pp. 103–104

Use the [data requirements](requirements.txt) in the Python 3.12 environment described in the [setup guide](../SETUP.md). [order_counts.py](order_counts.py) uses NumPy and pandas. [bars.py](bars.py) writes a chart named `orders.png` in the current directory. It refuses to overwrite an existing file. Use a fresh directory for another run.

[response.py](response.py) parses a saved JSON string offline. [busy_days.py](busy_days.py) uses an in-memory SQLite database. Pages 107–108 compare tools and contain no named program to install or run.
