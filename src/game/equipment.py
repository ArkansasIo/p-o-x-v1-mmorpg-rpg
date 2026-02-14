# Equipment system (12 slots)
class Equipment:
    SLOTS = [
        "HEAD", "CHEST", "LEGS", "HANDS", "FEET", "SHOULDERS", "BELT", "NECK",
        "RING_1", "RING_2", "WEAPON_MAIN", "OFFHAND"
    ]

    def __init__(self):
        self.slots = {slot: None for slot in self.SLOTS}

    def equip(self, slot, item_id):
        if slot in self.SLOTS:
            self.slots[slot] = item_id
            return True
        return False

    def unequip(self, slot):
        if slot in self.SLOTS:
            self.slots[slot] = None
            return True
        return False
