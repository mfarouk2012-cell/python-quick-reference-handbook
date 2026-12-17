from importlib.util import find_spec
from pathlib import Path

spec = find_spec("fractions")
file = Path(spec.origin)
print(file.name)
print(file.parent == Path.cwd())
