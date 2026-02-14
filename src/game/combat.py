# Deterministic combat engine
from .stats import StatBlock

def calculate_damage(attacker_stats, defender_stats, skill_coeff, dmg_type, K=800):
    if dmg_type == 'PHYSICAL':
        raw = skill_coeff * attacker_stats.get_stat('ATK_P')
        def_stat = defender_stats.get_stat('DEF_P')
    else:
        raw = skill_coeff * attacker_stats.get_stat('ATK_M')
        def_stat = defender_stats.get_stat('DEF_M')
    mitigation = def_stat / (def_stat + K)
    dmg = raw * (1 - mitigation)
    return max(floor(dmg), 1)
