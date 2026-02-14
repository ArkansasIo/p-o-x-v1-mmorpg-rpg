# Guild system
class Guild:
    def __init__(self, guild_id, name):
        self.guild_id = guild_id
        self.name = name
        self.members = []

    def add_member(self, character_id, role="MEMBER"):
        self.members.append({"character_id": character_id, "role": role})

    def remove_member(self, character_id):
        self.members = [m for m in self.members if m["character_id"] != character_id]
