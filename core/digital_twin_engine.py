import json, os
from core.intent_graph_engine import IntentGraphEngine
from core.semantic_engine import SemanticEngine
from core.visual_engine import VisualEngine

class DigitalTwinEngine:
    PATH = "core/digital_twin.json"

    def __init__(self):
        self.twin = json.load(open(self.PATH)) if os.path.exists(self.PATH) else {}
        self.graph = IntentGraphEngine()
        self.semantic = SemanticEngine()
        self.visual = VisualEngine()

    def sync(self, page):
        self.twin[page] = {
            "flows": self.graph.graph.get(page, {}),
            "semantics": self.semantic.memory.get(page),
            "visual": self.visual.memory.get(page)
        }
        json.dump(self.twin, open(self.PATH, "w"), indent=2)