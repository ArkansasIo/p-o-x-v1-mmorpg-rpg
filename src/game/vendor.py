# Vendor inventory
class VendorInventory:
    def __init__(self, npc_id):
        self.npc_id = npc_id
        self.items = []

    def add_item(self, item_id, price, stock=None):
        self.items.append({"item_id": item_id, "price": price, "stock": stock})
