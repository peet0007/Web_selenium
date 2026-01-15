import json, os

class IntentGraphEngine:
    PATH = "core/intent_graph.json"

    def __init__(self):
        self.graph = json.load(open(self.PATH)) if os.path.exists(self.PATH) else {}

    def learn_transition(self, from_page, action, to_page):
        self.graph.setdefault(from_page, {})
        self.graph[from_page][action] = to_page
        self._save()

    def get_next_page(self, from_page, action):
        return self.graph.get(from_page, {}).get(action)

    def _save(self):
        json.dump(self.graph, open(self.PATH, "w"), indent=2)