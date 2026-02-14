# Status effects and buffs
class Effect:
    def __init__(self, effect_id, name, effect_type, duration_ms, mods, stack_rule, source_entity_id):
        self.effect_id = effect_id
        self.name = name
        self.effect_type = effect_type
        self.duration_ms = duration_ms
        self.mods = mods
        self.stack_rule = stack_rule
        self.source_entity_id = source_entity_id
