from functools import wraps

def logged(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print("Start")
        try:
            return fn(*args, **kwargs)
        finally:
            print("End")
    return wrapper

@logged
def double(n):
    return 2 * n

print(double.__name__)
print(double(4))
