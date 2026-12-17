from typing import NotRequired, TypedDict

class Shipment(TypedDict):
    id: int
    tracking: str | None
    note: NotRequired[str]

item: Shipment = {"id": 7, "tracking": None}
print("tracking" in item)
print(item["tracking"])
print("note" in item)
print(item.get("note", "No note"))
