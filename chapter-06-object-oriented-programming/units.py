class Meter:
    unit = "m"

a = Meter()
b = Meter()
a.unit = "km"
print(a.unit, b.unit)
Meter.unit = "cm"
print(a.unit, b.unit)
