# NPC template
class NPC:
    def __init__(self, npc_id, zone_id, name, npc_type, pos_x, pos_y, data):
        self.npc_id = npc_id
        self.zone_id = zone_id
        self.name = name
        self.npc_type = npc_type
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.data = data
