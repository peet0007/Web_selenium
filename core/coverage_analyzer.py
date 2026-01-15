from core.intent_graph_engine import IntentGraphEngine
import glob, re

class CoverageAnalyzer:
    def find_missing(self):
        graph = IntentGraphEngine().graph
        covered = set()

        for f in glob.glob("features/*.feature"):
            for line in open(f, encoding="utf-8"):
                if line.strip().startswith(("Given","When","Then")):
                    covered.add(line.strip())

        missing = []
        for src, actions in graph.items():
            for action, dest in actions.items():
                sig = f"When {action}"
                if sig not in covered:
                    missing.append((src, action, dest))
        return missing
