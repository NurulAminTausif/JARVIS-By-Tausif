class SecurityAgent:

    BLOCKED_WORDS = [
        "format",
        "delete system32",
        "rm -rf",
        "disable antivirus",
        "shutdown -s",
    ]

    def is_safe(self, text: str):

        text = text.lower()

        for word in self.BLOCKED_WORDS:
            if word in text:
                return False

        return True
    
    