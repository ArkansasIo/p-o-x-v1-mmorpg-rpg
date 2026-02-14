# Boss and world boss templates
class BossTemplate:
    def __init__(self, boss_id, name, level, base_stats, phases, loot_table_id):
        self.boss_id = boss_id
        self.name = name
        self.level = level
        self.base_stats = base_stats
        self.phases = phases
        self.loot_table_id = loot_table_id

class WorldBoss:
    def __init__(self, world_boss_id, boss_template_id, zone_id, spawn_schedule, state):
        self.world_boss_id = world_boss_id
        self.boss_template_id = boss_template_id
        self.zone_id = zone_id
        self.spawn_schedule = spawn_schedule
        self.state = state
