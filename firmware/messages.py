import config


class MessageStore:
    def __init__(self, limit=None):
        self.limit = config.MESSAGE_LIMIT if limit is None else limit
        self.items = []

    def add(self, username, message):
        if not isinstance(username, str) or not isinstance(message, str):
            raise ValueError("username and message must be strings")
        username = username.strip()
        message = message.strip()
        if not username:
            raise ValueError("username required")
        if not message:
            raise ValueError("message required")
        if len(username) > config.MESSAGE_MAX_USERNAME:
            raise ValueError("username too long")
        if len(message) > config.MESSAGE_MAX_TEXT:
            raise ValueError("message too long")
        item = {"username": username, "message": message}
        self.items.append(item)
        if len(self.items) > self.limit:
            del self.items[0 : len(self.items) - self.limit]
        return item

    def all(self):
        return list(self.items)
