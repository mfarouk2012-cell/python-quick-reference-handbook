[Book index](../README.md)  ·  [Previous chapter](../chapter-05-functions/README.md)  ·  [Next chapter](../chapter-07-modules-packages-libraries/README.md)

# 06 · Object-Oriented Programming

**Pages 75–88** · 14 named files · Classes, objects, inheritance, methods and composition

This chapter uses the Python standard library.

Run commands from this chapter folder. Use `python` inside an activated environment or `py -3` with the Windows launcher in place of `python3`. For an automated check from the book folder, run `python3 tests/check_examples.py --chapter 6`.

| Page | File | Topic | Command | Expected result |
| ---: | --- | --- | --- | --- |
| 75 | [meters.py](meters.py) | Object-Oriented Programming | `python3 meters.py` | `3 8`<br>`False` |
| 76 | [advance.py](advance.py) | How methods receive self | `python3 advance.py` | `5 None` |
| 77 | [units.py](units.py) | Class and instance data | `python3 units.py` | `km m`<br>`km cm` |
| 78 | [bags.py](bags.py) | Shared lists | `python3 bags.py` | `['A'] []`<br>`False` |
| 79 | [parse_meter.py](parse_meter.py) | Three kinds of methods | `python3 parse_meter.py` | `8 True` |
| 80 | [box_area.py](box_area.py) | Computed properties | `python3 box_area.py` | `12 20` |
| 81 | [labels.py](labels.py) | Inheritance | `python3 labels.py` | `Size S Size L` |
| 82 | [sale.py](sale.py) | Override a method | `python3 sale.py` | `Item`<br>`Item!` |
| 83 | [route.py](route.py) | Method resolution order | `python3 route.py` | `LB LR` |
| 84 | [panel.py](panel.py) | Composition | `python3 panel.py` | `[Ready]` |
| 85 | [status.py](status.py) | Duck typing | `python3 status.py` | `Ready Wait` |
| 86 | [timer.py](timer.py) | Two ways to show an object | `python3 timer.py` | `7 min`<br>`Timer(7)` |
| 87 | [seats_equal.py](seats_equal.py) | Define equality | `python3 seats_equal.py` | `True False` |
| 88 | [coordinates.py](coordinates.py) | Data classes | `python3 coordinates.py` | `Point(x=2, y=3)`<br>`True` |

### Which object owns the data? · pp. 77–78

[units.py](units.py) changes the class attribute after setting an attribute on one meter. Predict which unit each meter will display. Then run [bags.py](bags.py) and check the final identity test. Each bag gets its own list when the instance is created.
