# Point of Interest (POI) definition
class POI:
    def __init__(self, poi_id, zone_id, poi_type, name, pos_x, pos_y, data):
        self.poi_id = poi_id
        self.zone_id = zone_id
        self.poi_type = poi_type
        self.name = name
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.data = data
