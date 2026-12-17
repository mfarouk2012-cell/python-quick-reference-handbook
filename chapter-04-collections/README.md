[Book index](../README.md)  ·  [Previous chapter](../chapter-03-operators-control-flow/README.md)  ·  [Next chapter](../chapter-05-functions/README.md)

# 04 · Collections

**Pages 43–60** · 18 named files · Lists, tuples, dictionaries, sets, copying

This chapter uses the Python standard library.

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 4`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 43 | [list_readings.py](list_readings.py) | Collections | `python3 list_readings.py` | `3 9`<br>`[3, 8, 9]` |
| 44 | [slices.py](slices.py) | Slices and updates | `python3 slices.py` | `[3, 7, 8, 9]`<br>`[3, 6, 9]` |
| 45 | [add_items.py](add_items.py) | List methods | `python3 add_items.py` | `[1, [2, 3]] 2`<br>`[1, 2, 3] 3` |
| 46 | [fruit.py](fruit.py) | Sort and delete | `python3 fruit.py` | `['fig', 'pear', 'plum']`<br>`['pear', 'fig', 'plum']`<br>`['fig', 'pear', 'plum'] None` |
| 47 | [single.py](single.py) | Tuples | `python3 single.py` | `(7,) 1`<br>`7 int` |
| 48 | [point.py](point.py) | Pack and unpack | `python3 point.py` | `3 4`<br>`('A', [3, 4, 5])` |
| 49 | [stock.py](stock.py) | Dictionary lookups | `python3 stock.py` | `4`<br>`0`<br>`False` |
| 50 | [products.py](products.py) | Iterate over a dictionary | `python3 products.py` | `pen 4`<br>`bag 1`<br>`pad 2`<br>`7` |
| 51 | [restock.py](restock.py) | Update a dictionary | `python3 restock.py` | `0 1`<br>`0 2`<br>`{'pen': 6, 'pad': 0}` |
| 52 | [merge.py](merge.py) | Merge and read nested data | `python3 merge.py` | `2 3`<br>`{'x': 1}` |
| 53 | [tags.py](tags.py) | Sets and frozensets | `python3 tags.py` | `['a', 'b', 'c']`<br>`2 False` |
| 54 | [groups.py](groups.py) | Set operations | `python3 groups.py` | `True`<br>`[1, 2, 3, 4]`<br>`[1, 3]` |
| 55 | [alias.py](alias.py) | Two names, one list | `python3 alias.py` | `[3, 8] True`<br>`[3, 8] [0]` |
| 56 | [copies.py](copies.py) | Shallow and deep copies | `python3 copies.py` | `[[8]] [[8]] [[3]]`<br>`True` |
| 57 | [catalog.py](catalog.py) | Choose a collection | `python3 catalog.py` | `4 2`<br>`sale 4` |
| 58 | [seats_map.py](seats_map.py) | Which keys work? | `python3 seats_map.py` | `window`<br>`2` |
| 59 | [counts.py](counts.py) | Count and group items | `python3 counts.py` | `2 0`<br>`{'a': 2, 'b': 1}` |
| 60 | [waiting.py](waiting.py) | Stacks and queues | `python3 waiting.py` | `A`<br>`C`<br>`['B']` |

### Two names for one list · pp. 55–56

In a copy of [alias.py](alias.py), replace `alias = items` with `alias = items.copy()`. The first print now shows `[3, 6] False`. Then try [copies.py](copies.py) to see why copying the outer list still leaves a shared inner list.
