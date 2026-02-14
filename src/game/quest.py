# Quest system
class Quest:
    def __init__(self, quest_id, name, objectives, rewards):
        self.quest_id = quest_id
        self.name = name
        self.objectives = objectives
        self.rewards = rewards
        self.status = 'active'
        self.progress = {}

    def complete(self):
        self.status = 'completed'
