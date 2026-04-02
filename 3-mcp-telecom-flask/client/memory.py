class ConversationMemory:
    def __init__(self):
        self.history = []

    def add(self, role, content):
        self.history.append({"role": role, "content": content})

    def get_context(self):
        context = ""
        for h in self.history[-5:]:
            context += f"{h['role']}: {h['content']}\n"
        return context
