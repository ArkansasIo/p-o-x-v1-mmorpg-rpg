# Interstellar travel logic
class TravelNode:
    def __init__(self, node_id, system_id, node_type, name, pos_x, pos_y, data):
        self.node_id = node_id
        self.system_id = system_id
        self.node_type = node_type
        self.name = name
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.data = data

class TravelEdge:
    def __init__(self, edge_id, from_node_id, to_node_id, travel_seconds, risk_level, fuel_cost, requirements):
        self.edge_id = edge_id
        self.from_node_id = from_node_id
        self.to_node_id = to_node_id
        self.travel_seconds = travel_seconds
        self.risk_level = risk_level
        self.fuel_cost = fuel_cost
        self.requirements = requirements
