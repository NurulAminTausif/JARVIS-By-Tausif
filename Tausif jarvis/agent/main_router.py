class MainRouter:
    def __init__(self):
        print("[MainRouter] Online")

    def route(self, text):
        text = text.lower()

        if "code" in text:
            return "coding"

        if "vision" in text or "screen" in text:
            return "vision"

        return "chat"
    def route(self, text: str):

        text = text.lower()

        if any(word in text for word in ["code", "python", "program"]):
            return "coding"

        if any(word in text for word in ["screen", "see", "camera"]):
            return "vision"

        if any(word in text for word in ["browser", "website", "google"]):
            return "browser"

        if any(word in text for word in ["remember", "memory"]):
            return "memory"

        return "general"