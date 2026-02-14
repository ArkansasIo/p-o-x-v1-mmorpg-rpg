# Monster/enemy template
class Monster:
    def __init__(self, monster_id, name, biome, level_min, level_max, base_stats, abilities, ai_profile, loot_table_id):
        self.monster_id = monster_id
        self.name = name
        self.biome = biome
        self.level_min = level_min
        self.level_max = level_max
        self.base_stats = base_stats
        self.abilities = abilities
        self.ai_profile = ai_profile
        self.loot_table_id = loot_table_id
