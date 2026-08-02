# Represents a single inventory item.
# Stores item details and converts them to a dictionary for saving.

class Item:
    def __init__(self, name, category, quantity, cost, supplier, purchase_date):
        self.name = name
        self.category = category
        self.quantity = quantity
        self.cost = cost
        self.supplier = supplier
        self.purchase_date = purchase_date

    def to_dict(self):
        return {
            "name": self.name,
            "category": self.category,
            "quantity": self.quantity,
            "cost": self.cost,
            "supplier": self.supplier,
            "purchase_date": self.purchase_date
        }
