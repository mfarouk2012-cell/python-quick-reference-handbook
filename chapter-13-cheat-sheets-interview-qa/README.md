[Book index](../README.md)  ·  [Previous chapter](../chapter-12-debugging-testing/README.md)

# 13 · Cheat Sheets & Interview Q&A

**Pages 157–168** · 12 named files · Syntax lookup, built-ins, review questions and answers

This chapter uses the Python standard library.

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 13`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 157 | [empty_rack.py](empty_rack.py) | Cheat Sheets & Interview Q&A | `python3 empty_rack.py` | `Rack 2 is empty` |
| 158 | [group_terms.py](group_terms.py) | Operators at a glance | `python3 group_terms.py` | `10 18`<br>`-3 2 -7` |
| 159 | [pair_counts.py](pair_counts.py) | Common built-ins | `python3 pair_counts.py` | `A 4`<br>`C 7` |
| 160 | [color_fields.py](color_fields.py) | String operations | `python3 color_fields.py` | `['red', '', 'tan']`<br>`red\|\|tan` |
| 161 | [unique_bins.py](unique_bins.py) | Collection methods | `python3 unique_bins.py` | `[1, 2, 3]`<br>`[3, 1]` |
| 162 | [ticket_bill.py](ticket_bill.py) | Calls and methods | `python3 ticket_bill.py` | `11`<br>`10` |
| 163 | [row_stream.py](row_stream.py) | Imports and files | `python3 row_stream.py` | `7` |
| 164 | [qty_errors.py](qty_errors.py) | Find the failing step | `python3 qty_errors.py` | `Missing`<br>`Bad text`<br>`0` |
| 165 | [shared_shelf.py](shared_shelf.py) | Q&A on shared data | `python3 shared_shelf.py` | `[['A', 'B']]`<br>`[['A', 'B'], ['C']]`<br>`False True` |
| 166 | [first_reading.py](first_reading.py) | Q&A on scope and flow | `python3 first_reading.py` | `0 9`<br>`missing` |
| 167 | [ballot_boxes.py](ballot_boxes.py) | Q&A on objects and imports | `python3 ballot_boxes.py` | `1 0`<br>`False` |
| 168 | [stopped_stream.py](stopped_stream.py) | Q&A on a failed read | `python3 stopped_stream.py` | `3`<br>`Bad line`<br>`True Done` |

### Review before you run

Predict each output on pages 165–168. Start with [shared_shelf.py](shared_shelf.py). The outer lists differ, yet the nested lists share an object. Compare it with the [copy example on page 56](../chapter-04-collections/copies.py).

On page 168, [stopped_stream.py](stopped_stream.py) catches a conversion error. Track the file and the generator separately. The last line shows `True Done`. The compact lookup rows on pages 157–164 are fragments, and the table above links to their accompanying runnable examples.
