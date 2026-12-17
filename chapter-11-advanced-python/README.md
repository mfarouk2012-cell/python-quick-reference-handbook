[Book index](../README.md)  ·  [Previous chapter](../chapter-10-errors-exceptions/README.md)  ·  [Next chapter](../chapter-12-debugging-testing/README.md)

# 11 · Advanced Python

**Pages 133–146** · 13 named files · Comprehensions, iterators, generators, decorators, typing

This chapter uses the Python standard library.

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 11`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 133 | [even_squares.py](even_squares.py) | Advanced Python | `python3 even_squares.py` | `[0, 4, 16]`<br>`True` |
| 134 | [scan_prices.py](scan_prices.py) | Choose the result type | `python3 scan_prices.py` | `['A', 'B', 'A']`<br>`['A', 'B']`<br>`{'A': 5, 'B': 7}` |
| 135 | [two_readers.py](two_readers.py) | Iterable or iterator? | `python3 two_readers.py` | `2`<br>`5`<br>`End`<br>`2`<br>`True` |
| 136 | [byte_chunks.py](byte_chunks.py) | Stop at a sentinel | `python3 byte_chunks.py` | `0`<br>`b'AB'`<br>`[b'CD', b'E']`<br>`Done` |
| 137 | [running_sum.py](running_sum.py) | Pause at yield | `python3 running_sum.py` | `3`<br>`[8, 10]`<br>`[]` |
| 138 | [square_stream.py](square_stream.py) | Consume a generator | `python3 square_stream.py` | `4`<br>`25`<br>`0`<br>`29` |
| 139 | [currency_labels.py](currency_labels.py) | How closures work | `python3 currency_labels.py` | `8 EUR`<br>`8 USD`<br>`12 EUR` |
| 140 | [logged_call.py](logged_call.py) | Wrap a function | `python3 logged_call.py` | `double`<br>`Start`<br>`End`<br>`8` |
| 141 | [block_exit.py](block_exit.py) | Enter and exit a block | `python3 block_exit.py` | `Enter`<br>`Exit`<br>`Enter`<br>`Exit`<br>`Bad row` |
| 142 | [hold_seat.py](hold_seat.py) | Release a resource | `python3 hold_seat.py` | `True`<br>`Canceled`<br>`set()` |
| 143 | [best_score.py](best_score.py) | Read a type hint | `python3 best_score.py` | `Best 8`<br>`No scores`<br>`Best 0` |
| 144 | [shipment_keys.py](shipment_keys.py) | Optional keys and values | `python3 shipment_keys.py` | `True`<br>`None`<br>`False`<br>`No note` |
| 146 | [gather_labels.py](gather_labels.py) | Run two coroutines | `python3 gather_labels.py` | `['Box A', 'Box B']` |

### Where did the values go? · p. 138

[square_stream.py](square_stream.py) consumes one square with `next`. The first `sum` consumes the remaining values, so the next sum is zero. The last line builds a fresh generator.

Page 145 compares concurrency models. Run [gather_labels.py](gather_labels.py) from the terminal for page 146 so the script can start its own event loop.
