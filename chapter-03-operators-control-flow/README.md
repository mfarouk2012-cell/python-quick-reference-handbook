[Book index](../README.md)  ·  [Previous chapter](../chapter-02-variables-data-types/README.md)  ·  [Next chapter](../chapter-04-collections/README.md)

# 03 · Operators & Control Flow

**Pages 29–42** · 14 named files · Arithmetic, comparisons, decisions, loops, patterns

This chapter uses the Python standard library.

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 3`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 29 | [boxes.py](boxes.py) | Operators & Control Flow | `python3 boxes.py` | `2 1`<br>`-3 2` |
| 30 | [points.py](points.py) | Operator precedence | `python3 points.py` | `14`<br>`20` |
| 31 | [lists.py](lists.py) | Equality and identity | `python3 lists.py` | `True False True`<br>`[4, 7, 9] [4, 7]` |
| 32 | [average.py](average.py) | Short-circuit logic | `python3 average.py` | `0 False`<br>`3 True`<br>`6 False` |
| 33 | [flags.py](flags.py) | Bitwise operators | `python3 flags.py` | `2`<br>`010` |
| 34 | [delivery.py](delivery.py) | Choosing a branch | `python3 delivery.py` | `0` |
| 35 | [pickup.py](pickup.py) | Conditional expressions | `python3 pickup.py` | `5` |
| 36 | [command.py](command.py) | Matching a pattern | `python3 command.py` | `Move 2` |
| 37 | [steps.py](steps.py) | Guards on a match | `python3 steps.py` | `Invalid step` |
| 38 | [even_numbers.py](even_numbers.py) | Loops and ranges | `python3 even_numbers.py` | `[2, 4, 6]`<br>`12` |
| 39 | [scores.py](scores.py) | Number and pair items | `python3 scores.py` | `1 A 8`<br>`2 B 5` |
| 40 | [countdown.py](countdown.py) | Controlling a while loop | `python3 countdown.py` | `4`<br>`2` |
| 41 | [search.py](search.py) | When a loop finishes | `python3 search.py` | `Found 7` |
| 42 | [seats.py](seats.py) | Nested loops | `python3 seats.py` | `1 full`<br>`2 2`<br>`3 1` |

### When does a loop finish? · p. 41

In a copy of [search.py](search.py), replace `target = 7` with `target = 8`. The loop now finishes without `break`, so the `else` suite prints `Missing 8`. Compare that with the original run.
