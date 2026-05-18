class EmotionAgent:
    def __init__(self):
        self.current_emotion = "neutral"

        self.emotion_map = {
            "happy": [
                "happy", "great", "awesome", "amazing",
                "good", "nice", "love", "excited"
            ],

            "sad": [
                "sad", "depressed", "cry", "upset",
                "hurt", "bad", "lonely"
            ],

            "angry": [
                "angry", "mad", "hate", "annoyed",
                "furious"
            ],

            "urgent": [
                "fast", "quick", "urgent", "now",
                "immediately"
            ]
        }

    def detect_emotion(self, text: str):
        text = text.lower()

        for emotion, words in self.emotion_map.items():
            for word in words:
                if word in text:
                    self.current_emotion = emotion
                    return emotion

        self.current_emotion = "neutral"
        return "neutral"

    def get_response_style(self):
        styles = {
            "happy": "enthusiastic",
            "sad": "calm and supportive",
            "angry": "professional and calm",
            "urgent": "fast and direct",
            "neutral": "normal"
        }

        return styles.get(self.current_emotion, "normal")