# Universe zone definition
class UniverseZone:
    def __init__(self, zone_id, celestial_body_id, name, recommended_level_min, recommended_level_max, topology):
        self.zone_id = zone_id
        self.celestial_body_id = celestial_body_id
        self.name = name
        self.recommended_level_min = recommended_level_min
        self.recommended_level_max = recommended_level_max
        self.topology = topology
