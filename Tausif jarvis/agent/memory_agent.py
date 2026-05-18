import json
from pathlib import Path


class MemoryAgent:
    def __init__(self):
        self.memory_file = Path("memory.json")

        if not self.memory_file.exists():
            with open(self.memory_file, "w", encoding="utf-8") as f:
                json.dump({}, f)

        self.memory = self.load_memory()

    def load_memory(self):
        try:
            with open(self.memory_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return {}

    def save_memory(self):
        with open(self.memory_file, "w", encoding="utf-8") as f:
            json.dump(self.memory, f, indent=4)

    def remember(self, key, value):
        self.memory[key] = value
        self.save_memory()
        print(f"[Memory] Saved: {key} = {value}")

    def recall(self, key):
        return self.memory.get(key, None)

    def forget(self, key):
        if key in self.memory:
            del self.memory[key]
            self.save_memory()
            print(f"[Memory] Removed: {key}")

    def all_memories(self):
        return self.memory