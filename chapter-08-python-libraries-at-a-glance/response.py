import json

body = '{"id": 7, "items": 4}'
order = json.loads(body)
print(order["items"])
