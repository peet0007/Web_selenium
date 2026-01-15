import json, os, difflib
import re

class HealingEngine:

    def __init__(self):
        self.path = "core/dom_memory.json"
        self.memory = json.load(open(self.path)) if os.path.exists(self.path) else {}

    def heal(self, key, driver):
        if key not in self.memory:
            return None

        old = self.memory[key]
        dom = driver.page_source

        candidates = re.findall(r'id="([^"]+)"', dom)

        for cid in candidates:
            new = f"//*[@id='{cid}']"
            if difflib.SequenceMatcher(None, old, new).ratio() > 0.65:
                return new
        return None

    def learn(self, key, xpath):
        self.memory[key] = xpath
        json.dump(self.memory, open(self.path, "w"), indent=2)
