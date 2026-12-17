from contextlib import contextmanager

@contextmanager
def hold(taken, seat):
    if seat in taken:
        raise ValueError("Busy")
    taken.add(seat)
    try:
        yield seat
    finally:
        taken.remove(seat)

taken = set()
try:
    with hold(taken, "B4") as seat:
        print(seat in taken)
        raise ValueError("Canceled")
except ValueError as err:
    print(err)
print(taken)
