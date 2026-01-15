import json, os
from core.intent_graph_engine import IntentGraphEngine

class CIGuardian:

    def __init__(self):
        self.graph = IntentGraphEngine()
        self.path = "core/risk_memory.json"
        self.memory = json.load(open(self.path)) if os.path.exists(self.path) else {}

    def evaluate(self, run_metrics):
        total_flows = sum(len(v) for v in self.graph.graph.values())
        exercised = run_metrics.get("flows_exercised", 0)
        broken = run_metrics.get("flows_broken", 0)
        rerouted = run_metrics.get("flows_rerouted", 0)

        coverage = exercised / max(1, total_flows)
        risk_score = (broken * 3 + rerouted * 1.5) * (1 - coverage)

        verdict = "BLOCK" if risk_score > 0.4 else "ALLOW"

        self.memory["last_run"] = {
            "coverage": coverage,
            "risk_score": risk_score,
            "verdict": verdict
        }
        json.dump(self.memory, open(self.path, "w"), indent=2)

        return verdict, risk_score