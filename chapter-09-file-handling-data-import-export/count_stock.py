from openpyxl import load_workbook

book = load_workbook("stock.xlsx")
cell = book["Stock"]["B2"]
cell.value += 2
with open("counted.xlsx", "xb") as out:
    book.save(out)
book.close()

for name in ["stock.xlsx", "counted.xlsx"]:
    check = load_workbook(name)
    print(name, check["Stock"]["B2"].value)
    check.close()
