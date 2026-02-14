# Monster/NPC AI FSM
class MonsterAI:
    def __init__(self, profile, params):
        self.profile = profile
        self.params = params
        self.state = 'IDLE'

    def tick(self, context):
        # Simple FSM: IDLE -> PATROL -> AGGRO -> ATTACK -> EVADE/RETURN
        if self.state == 'IDLE':
            self.state = 'PATROL'
        elif self.state == 'PATROL':
            # Check for player proximity
            self.state = 'AGGRO'
        elif self.state == 'AGGRO':
            # Select target and attack
            self.state = 'ATTACK'
        elif self.state == 'ATTACK':
            # If target lost or out of range
            self.state = 'EVADE/RETURN'
        elif self.state == 'EVADE/RETURN':
            self.state = 'IDLE'
