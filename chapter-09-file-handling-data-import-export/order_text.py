import json

text = '{"items":[{"qty":2}],"paid":true}'
order = json.loads(text)
print(order["items"][0]["qty"])
print(order["paid"])
print(json.dumps(order["items"]))
