# Companion/Infector builder (P-O-X-inspired)
class CompanionBuilder:
    def __init__(self, head, body, tail):
        self.head = head
        self.body = body
        self.tail = tail

    def build(self):
        # Derive stats/abilities from parts
        stats = {}
        abilities = []
        for part in [self.head, self.body, self.tail]:
            for stat, value in part.get('stats', {}).items():
                stats[stat] = stats.get(stat, 0) + value
            abilities.extend(part.get('abilities', []))
        # Apply set bonuses if parts match family/rarity
        return stats, abilities
