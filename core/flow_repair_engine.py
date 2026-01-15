from core.intent_graph_engine import IntentGraphEngine

class FlowRepairEngine:
    def __init__(self):
        self.graph = IntentGraphEngine()

    def repair(self, from_page, expected_to, driver):
        # Try to find any known outgoing action that leads somewhere
        candidates = self.graph.graph.get(from_page, {})
        for action, next_page in candidates.items():
            if next_page != expected_to:
                # Found alternate route
                return action, next_page
        return None, None

    def learn(self, from_page, action, to_page):
        self.graph.learn_transition(from_page, action, to_page)
