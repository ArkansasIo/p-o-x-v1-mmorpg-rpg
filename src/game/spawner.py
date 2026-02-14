# Spawner definition
class Spawner:
    def __init__(self, spawner_id, zone_id, biome_id, monster_id, spawn_count, respawn_seconds, area):
        self.spawner_id = spawner_id
        self.zone_id = zone_id
        self.biome_id = biome_id
        self.monster_id = monster_id
        self.spawn_count = spawn_count
        self.respawn_seconds = respawn_seconds
        self.area = area
