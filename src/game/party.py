# Party system
class Party:
    def __init__(self, leader_id):
        self.leader_id = leader_id
        self.members = [leader_id]

    def add_member(self, character_id):
        if character_id not in self.members:
            self.members.append(character_id)

    def remove_member(self, character_id):
        if character_id in self.members:
            self.members.remove(character_id)
