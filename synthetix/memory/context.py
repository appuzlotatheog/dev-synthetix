from typing import List, Dict, Any

class Memory:
    """
    Manages the short-term context of the conversation.
    """
    def __init__(self, limit: int = 20):
        self.messages: List[Dict[str, str]] = []
        self.limit = limit

    def add_message(self, role: str, content: str):
        self.messages.append({"role": role, "content": content})
        if len(self.messages) > self.limit:
            # Keep system prompt if it's the first message
            if self.messages[0]["role"] == "system":
                self.messages = [self.messages[0]] + self.messages[-(self.limit-1):]
            else:
                self.messages = self.messages[-self.limit:]

    def get_messages(self) -> List[Dict[str, str]]:
        return self.messages

    def clear(self):
        self.messages = []
