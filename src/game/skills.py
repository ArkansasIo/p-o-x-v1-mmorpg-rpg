# Skills and abilities
class Skill:
    def __init__(self, skill_id, name, class_code, coeff_k, dmg_type, cooldown_ms, cost_mp, applies_effect_id, tags):
        self.skill_id = skill_id
        self.name = name
        self.class_code = class_code
        self.coeff_k = coeff_k
        self.dmg_type = dmg_type
        self.cooldown_ms = cooldown_ms
        self.cost_mp = cost_mp
        self.applies_effect_id = applies_effect_id
        self.tags = tags
