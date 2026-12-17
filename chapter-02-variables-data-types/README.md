[Book index](../README.md)  ·  [Previous chapter](../chapter-01-python-fundamentals/README.md)  ·  [Next chapter](../chapter-03-operators-control-flow/README.md)

# 02 · Variables & Data Types

**Pages 17–28** · 12 named files · Names, numbers, strings, conversions, text and bytes

This chapter uses the Python standard library.

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 2`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 17 | [names.py](names.py) | Variables & Data Types | `python3 names.py` | `9 7` |
| 18 | [range_ends.py](range_ends.py) | Unpacking values | `python3 range_ends.py` | `2 5`<br>`5 2` |
| 19 | [readings.py](readings.py) | Numbers and missing values | `python3 readings.py` | `False True`<br>`5.0` |
| 20 | [inspect_values.py](inspect_values.py) | Inspect a type | `python3 inspect_values.py` | `int`<br>`float`<br>`complex`<br>`bool`<br>`NoneType`<br>`True` |
| 21 | [count.py](count.py) | Conversion and truth | `python3 count.py` | `True`<br>`False`<br>`43` |
| 22 | [tenths.py](tenths.py) | Precision and rounding | `python3 tenths.py` | `0.30000000000000004`<br>`True`<br>`0.3` |
| 23 | [accents.py](accents.py) | Strings and Unicode | `python3 accents.py` | `1 2`<br>`False`<br>`True` |
| 24 | [orbit.py](orbit.py) | Indexing and slicing | `python3 orbit.py` | `t`<br>`rbi`<br>`tibro` |
| 25 | [label_text.py](label_text.py) | Cleaning a string | `python3 label_text.py` | `red?`<br>`'  Red!  '` |
| 26 | [colors.py](colors.py) | Search, split and join | `python3 colors.py` | `['red', 'blue']`<br>`red/blue` |
| 27 | [receipt.py](receipt.py) | Formatting text | `python3 receipt.py` | `Total: 12.50`<br>`Qty: 003`<br>`Paid: yes`<br>`12.5` |
| 28 | [cafe.py](cafe.py) | Text and bytes | `python3 cafe.py` | `4 5`<br>`63 61 66 c3 a9`<br>`True` |

### How close is close enough? · p. 22

Run [tenths.py](tenths.py) and compare the first and last lines. In a practice copy, add `print(total == 0.3)`. Exact equality prints `False` here, even though `isclose` returns `True`. Save [accents.py](accents.py) and [cafe.py](cafe.py) as UTF-8 if you edit them.
