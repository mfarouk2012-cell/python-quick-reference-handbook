import json
from io import StringIO

with StringIO('[{"id": 7}]') as f:
    rows = json.load(f)
print(rows[0]["id"])
