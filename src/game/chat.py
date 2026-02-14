# Chat and presence system
class Chat:
    def __init__(self):
        self.messages = []

    def send_message(self, from_id, to_id, scope, message):
        self.messages.append({
            "from": from_id,
            "to": to_id,
            "scope": scope,
            "message": message
        })
