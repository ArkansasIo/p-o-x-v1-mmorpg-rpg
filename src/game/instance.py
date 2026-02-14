# Instance (dungeon/raid/trial) logic
class Instance:
    def __init__(self, instance_id, template, participants):
        self.instance_id = instance_id
        self.template = template
        self.participants = participants
        self.status = 'LOBBY'

    def start(self):
        self.status = 'RUNNING'

    def complete(self):
        self.status = 'COMPLETED'

    def abandon(self):
        self.status = 'ABANDONED'
