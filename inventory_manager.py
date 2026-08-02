# Manages all inventory operations.
# Adds and removes items.
# Calculates total inventory value.
# Saves and loads items from a JSON file.

import json
from item import Item

class InventoryManager:
    def __init__(self):
        self.items = []

    def add_item(self, item: Item):
        self.items.append(item)

    def remove_item(self, name):
        self.items = [i for i in self.items if i.name != name]

    def get_total_value(self):
        return sum(i.cost * i.quantity for i in self.items)

    def save_to_json(self, filename="data.json"):
        with open(filename, "w") as f:
            json.dump([i.to_dict() for i in self.items], f, indent=4)

    def load_from_json(self, filename="data.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
                self.items = [Item(**item) for item in data]
        except FileNotFoundError:
            self.items = []
