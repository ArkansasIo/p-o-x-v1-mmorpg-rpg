# Monster/NPC AI FSM
class MonsterAI:
    def __init__(self, profile, params):
        self.profile = profile
        self.params = params
        self.state = 'IDLE'

    def tick(self, context):
        # Simple FSM: IDLE -> PATROL -> AGGRO -> ATTACK -> EVADE/RETURN
        pass
