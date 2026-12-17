from importlib.util import find_spec

print(find_spec("pygments") is not None)
