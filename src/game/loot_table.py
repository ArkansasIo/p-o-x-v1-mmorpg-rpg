# Loot table definition
class LootTable:
    def __init__(self, loot_table_id, rolls, entries):
        self.loot_table_id = loot_table_id
        self.rolls = rolls
        self.entries = entries  # [{item_id, weight, min_qty, max_qty}]
