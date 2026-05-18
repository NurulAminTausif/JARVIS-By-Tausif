class CodingAgent:
    def __init__(self):
        print("[CodingAgent] Ready")

    def handle(self, task):
        return f"Coding task completed: {task}"

    def run(self, task):
        return f"Coding Agent handling: {task}"