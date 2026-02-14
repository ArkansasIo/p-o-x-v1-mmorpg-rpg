# Entity definitions: Player, NPC, Monster, Companion
class Entity:
    def __init__(self, entity_id, name, stats):
        self.entity_id = entity_id
        self.name = name
        self.stats = stats
        self.hp = self.stats.get_stat('HP_MAX')
        self.mp = self.stats.get_stat('MP_MAX')

class Player(Entity):
    def __init__(self, entity_id, name, stats, character_id):
        super().__init__(entity_id, name, stats)
        self.character_id = character_id
        # Add inventory, equipment, skills, etc.

class Monster(Entity):
    def __init__(self, entity_id, name, stats, ai_profile):
        super().__init__(entity_id, name, stats)
        self.ai_profile = ai_profile

class Companion(Entity):
    def __init__(self, entity_id, name, stats, parts):
        super().__init__(entity_id, name, stats)
        self.parts = parts
