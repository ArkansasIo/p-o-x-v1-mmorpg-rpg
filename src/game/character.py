# Character class
class Character:
    def __init__(self, character_id, name, class_code, subclass_code, race_code, level=1, xp=0, gold=0):
        self.character_id = character_id
        self.name = name
        self.class_code = class_code
        self.subclass_code = subclass_code
        self.race_code = race_code
        self.level = level
        self.xp = xp
        self.gold = gold
        self.inventory = []
        self.equipment = {}
        self.quests = []
        self.zone_id = None
        self.pos_x = 0.0
        self.pos_y = 0.0
