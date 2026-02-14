# Celestial body definition
class CelestialBody:
    def __init__(self, body_id, system_id, parent_body_id, body_type, name, orbit_index, gravity, atmosphere, temperature_band, biome_profile, lore):
        self.body_id = body_id
        self.system_id = system_id
        self.parent_body_id = parent_body_id
        self.body_type = body_type
        self.name = name
        self.orbit_index = orbit_index
        self.gravity = gravity
        self.atmosphere = atmosphere
        self.temperature_band = temperature_band
        self.biome_profile = biome_profile
        self.lore = lore
