import json, os, re

class SemanticEngine:
    PATH = "core/ui_semantic_memory.json"

    def __init__(self):
        self.memory = json.load(open(self.PATH)) if os.path.exists(self.PATH) else {}

    def infer_semantics(self, driver):
        dom = driver.page_source.lower()
        semantics = {}

        if "password" in dom:
            semantics["page_type"] = "AUTH"
        if "login" in dom or "sign in" in dom:
            semantics["flow_type"] = "LOGIN"
        if "submit" in dom:
            semantics.setdefault("controls", []).append("SUBMIT")
        if "forgot" in dom:
            semantics.setdefault("controls", []).append("RECOVERY")

        return semantics

    def learn(self, page, semantics):
        self.memory[page] = semantics
        json.dump(self.memory, open(self.PATH,"w"), indent=2)
