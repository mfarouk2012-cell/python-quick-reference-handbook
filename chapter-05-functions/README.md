[Book index](../README.md)  ·  [Previous chapter](../chapter-04-collections/README.md)  ·  [Next chapter](../chapter-06-object-oriented-programming/README.md)

# 05 · Functions

**Pages 61–74** · 14 named files · Parameters, return values, scope, recursion, type hints

This chapter uses the Python standard library.

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 5`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 61 | [area.py](area.py) | Functions | `python3 area.py` | `12`<br>`22` |
| 62 | [portions.py](portions.py) | Print or return? | `python3 portions.py` | `7`<br>`None`<br>`2 1` |
| 63 | [shipping.py](shipping.py) | Arguments and defaults | `python3 shipping.py` | `6`<br>`10`<br>`10` |
| 64 | [pack.py](pack.py) | A fresh list for each call | `python3 pack.py` | `['A']`<br>`['B']` |
| 65 | [ticket.py](ticket.py) | Parameter kinds | `python3 ticket.py` | `('A', 1, False)`<br>`('B', 2, True)` |
| 66 | [scaled.py](scaled.py) | Unpack a call | `python3 scaled.py` | `24`<br>`24` |
| 67 | [totals.py](totals.py) | Collect extra arguments | `python3 totals.py` | `12`<br>`12 kg` |
| 68 | [report.py](report.py) | Forward a call | `python3 report.py` | `Total 12` |
| 69 | [names_local.py](names_local.py) | Where names live | `python3 names_local.py` | `10`<br>`3` |
| 70 | [multiply.py](multiply.py) | Closures | `python3 multiply.py` | `10 15` |
| 71 | [scores_key.py](scores_key.py) | Functions as values | `python3 scores_key.py` | `[('B', 3), ('A', 8)]`<br>`True False` |
| 72 | [even_twice.py](even_twice.py) | Filter and transform | `python3 even_twice.py` | `[4, 8]`<br>`[]` |
| 73 | [twice.py](twice.py) | Docstrings and type hints | `python3 twice.py` | `Return twice the input.`<br>`12`<br>`haha` |
| 74 | [factorial.py](factorial.py) | Recursion and the call stack | `python3 factorial.py` | `1 24` |

### When should a function reuse a list? · p. 64

[pack.py](pack.py) creates a fresh list when the caller omits the second argument. Append the following lines to a practice copy.

```python
bag = []
pack("A", bag)
pack("B", bag)
print(bag)
```

The last line displays `['A', 'B']` because both calls received the same list.
