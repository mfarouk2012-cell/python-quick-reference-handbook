from openpyxl import Workbook, load_workbook

book = Workbook()
sheet = book.active
sheet.title = "Stock"
sheet.append(["Item", "Qty"])
sheet.append(["Pen", 4])
with open("stock.xlsx", "xb") as out:
    book.save(out)

saved = load_workbook("stock.xlsx")
ws = saved["Stock"]
print(ws["A2"].value, ws["B2"].value)
saved.close()
