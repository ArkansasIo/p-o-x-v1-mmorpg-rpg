# RPG/MMORPG stats framework
from math import floor

def compute_stat(base, flat_add, percent_add, multipliers):
    return floor((base + flat_add) * (1 + percent_add) * multipliers)

# Example stat block
class StatBlock:
    def __init__(self, base_stats, flat_mods, percent_mods, multipliers):
        self.base_stats = base_stats
        self.flat_mods = flat_mods
        self.percent_mods = percent_mods
        self.multipliers = multipliers

    def get_stat(self, stat_code):
        base = self.base_stats.get(stat_code, 0)
        flat = self.flat_mods.get(stat_code, 0)
        pct = self.percent_mods.get(stat_code, 0)
        mult = self.multipliers.get(stat_code, 1)
        return compute_stat(base, flat, pct, mult)
