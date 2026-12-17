[Book index](../README.md)  ·  [Previous chapter](../chapter-08-python-libraries-at-a-glance/README.md)  ·  [Next chapter](../chapter-10-errors-exceptions/README.md)

# 09 · File Handling & Data Import/Export

**Pages 109–124** · 16 named files · Paths, TXT, CSV, JSON, Excel, safe file operations

Pages 119, 120 use third-party packages. See [setup](../SETUP.md) and [requirements.txt](requirements.txt).

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 9`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 109 | [locate_file.py](locate_file.py) | File Handling & Data Import/Export | `python3 locate_file.py` | `False`<br>`notes.txt .txt`<br>`True` |
| 110 | [snapshot.py](snapshot.py) | In memory and on disk | `python3 snapshot.py` | `sent`<br>`packed` |
| 111 | [log_status.py](log_status.py) | Choose an open mode | `python3 log_status.py` | `packed`<br>`sent` |
| 112 | [endings.py](endings.py) | Text and line endings | `python3 endings.py` | `63 61 66 c3 a9 0d 0a`<br>`'café\n'`<br>`True` |
| 113 | [days.py](days.py) | Read a file in stages | `python3 days.py` | `Day`<br>`['Mon', 'Tue', 'Wed']`<br>`''` |
| 114 | [stream_total.py](stream_total.py) | Stream a large file | `python3 stream_total.py` | `12`<br>`6` |
| 115 | [cart.py](cart.py) | Read and write CSV rows | `python3 cart.py` | `['item', 'qty']`<br>`['Tea, mint', '2'] 6` |
| 116 | [named_rows.py](named_rows.py) | Use CSV column names | `python3 named_rows.py` | `a,b`<br>`True` |
| 117 | [order_text.py](order_text.py) | Read nested JSON | `python3 order_text.py` | `2`<br>`True`<br>`[{"qty": 2}]` |
| 118 | [order_file.py](order_file.py) | Save and reload JSON | `python3 order_file.py` | `Café`<br>`True` |
| 119 | [read_stock.py](read_stock.py) | Read an Excel workbook | `python3 read_stock.py` | `Pen 4` |
| 120 | [count_stock.py](count_stock.py) | Save a workbook copy | `python3 count_stock.py` | `stock.xlsx 4`<br>`counted.xlsx 6` |
| 121 | [practice.py](practice.py) | Practice on a copy | `python3 practice.py` | `False True`<br>`True False` |
| 122 | [read_note.py](read_note.py) | File access errors | `python3 read_note.py` | `Check the path` |
| 123 | [check_order.py](check_order.py) | Validate CSV records | `python3 check_order.py` | `{'item': 'pen', 'qty': 4}`<br>`None` |
| 124 | [export_orders.py](export_orders.py) | Export orders to JSON | `python3 export_orders.py` | `Rejected 2`<br>`Saved 2` |

### Use a clean practice folder

Copy this chapter folder before running the scripts by hand. Several examples create files in exclusive mode. A second run in the same folder may raise `FileExistsError`. Keep your original files and run the example in a fresh copy.

| Pages | What to keep together | What to check |
| --- | --- | --- |
| 109 | [data/notes.txt](data/notes.txt) and [locate_file.py](locate_file.py) | The empty file is intentional. Run from this chapter folder. |
| 119–120 | [read_stock.py](read_stock.py) then [count_stock.py](count_stock.py) | Install the [Excel requirement](requirements.txt). The first script creates `stock.xlsx` with B2 equal to 4. The second writes `counted.xlsx` with B2 equal to 6 and keeps the original intact. |
| 123–124 | [orders.csv](orders.csv), [check_order.py](check_order.py) and [export_orders.py](export_orders.py) | Row 2 has no quantity. Two valid rows go to `orders.json`. |

The checker creates each prerequisite in a temporary folder, including the original workbook.
