class PlanningAgent:

    def create_plan(self, goal: str):

        goal = goal.lower()

        tasks = []

        if "youtube" in goal:
            tasks.extend([
                "open_browser",
                "search_youtube",
                "play_video"
            ])

        elif "message" in goal:
            tasks.extend([
                "open_whatsapp",
                "send_message"
            ])

        return tasks