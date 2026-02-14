# Sector definition
class Sector:
    def __init__(self, sector_id, name, coord_x, coord_y, security_level, description):
        self.sector_id = sector_id
        self.name = name
        self.coord_x = coord_x
        self.coord_y = coord_y
        self.security_level = security_level
        self.description = description
