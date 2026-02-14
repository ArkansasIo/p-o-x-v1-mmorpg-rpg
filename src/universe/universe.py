# Universe model: sectors, systems, celestial bodies, zones
class Sector:
    def __init__(self, sector_id, name, coord_x, coord_y, security_level, description):
        self.sector_id = sector_id
        self.name = name
        self.coord_x = coord_x
        self.coord_y = coord_y
        self.security_level = security_level
        self.description = description

class StarSystem:
    def __init__(self, system_id, sector_id, name, coord_x, coord_y, faction_control, discovery_level, data):
        self.system_id = system_id
        self.sector_id = sector_id
        self.name = name
        self.coord_x = coord_x
        self.coord_y = coord_y
        self.faction_control = faction_control
        self.discovery_level = discovery_level
        self.data = data

# ... Add CelestialBody, Zone, POI, TravelNode, TravelEdge, Ship classes
