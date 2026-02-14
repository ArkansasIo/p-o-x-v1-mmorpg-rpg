# Ship definition for universe travel
class Ship:
    def __init__(self, ship_id, character_id, ship_tier, fuel, modules):
        self.ship_id = ship_id
        self.character_id = character_id
        self.ship_tier = ship_tier
        self.fuel = fuel
        self.modules = modules
