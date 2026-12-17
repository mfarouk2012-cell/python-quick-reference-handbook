pickup = False
total = 20
if pickup:
    fee = 0
else:
    fee = 0 if total >= 50 else 5
print(fee)
