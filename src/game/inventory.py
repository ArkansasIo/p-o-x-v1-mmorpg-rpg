# Inventory system
class Inventory:
    def __init__(self, size=40):
        self.size = size
        self.slots = [None] * size

    def add_item(self, item_id, qty=1):
        for i in range(self.size):
            if self.slots[i] is None:
                self.slots[i] = {"item_id": item_id, "qty": qty}
                return True
        return False

    def remove_item(self, item_id, qty=1):
        for i in range(self.size):
            slot = self.slots[i]
            if slot and slot["item_id"] == item_id:
                if slot["qty"] > qty:
                    slot["qty"] -= qty
                    return True
                elif slot["qty"] == qty:
                    self.slots[i] = None
                    return True
        return False
