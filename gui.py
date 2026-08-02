# Builds the graphical user interface using Tkinter.
# Lets the user add items, view items, and see inventory summaries.
# Connects GUI actions to InventoryManager functions.

import tkinter as tk
from inventory_manager import InventoryManager
from item import Item
class InventoryGUI:
    def __init__(self):
        self.manager = InventoryManager()
        self.manager.load_from_json()

        self.window = tk.Tk()
        self.window.title("Petco Inventory Management System")

        tk.Button(self.window, text="Add Item", command=self.add_item_form).pack(pady=5)
        tk.Button(self.window, text="View Items", command=self.view_items).pack(pady=5)
        tk.Button(self.window, text="Summary", command=self.summary_window).pack(pady=5)

        self.window.mainloop()

    def add_item_form(self):
        form = tk.Toplevel()
        form.title("Add Item")

        fields = ["Name", "Category", "Quantity", "Cost", "Supplier", "Purchase Date"]
        entries = {}

        for f in fields:
            tk.Label(form, text=f).pack()
            entries[f] = tk.Entry(form)
            entries[f].pack()

        def save_item():
            item = Item(
                entries["Name"].get(),
                entries["Category"].get(),
                int(entries["Quantity"].get()),
                float(entries["Cost"].get()),
                entries["Supplier"].get(),
                entries["Purchase Date"].get()
            )
            self.manager.add_item(item)
            self.manager.save_to_json()
            form.destroy()

        tk.Button(form, text="Save Item", command=save_item).pack(pady=10)

    def view_items(self):
        view = tk.Toplevel()
        view.title("Inventory Items")

        for item in self.manager.items:
            tk.Label(view, text=f"{item.name} | {item.category} | Qty: {item.quantity} | Cost: ${item.cost}").pack()

    def summary_window(self):
        summary = tk.Toplevel()
        summary.title("Inventory Summary")

        total = self.manager.get_total_value()
        tk.Label(summary, text=f"Total Inventory Value: ${total:.2f}").pack()