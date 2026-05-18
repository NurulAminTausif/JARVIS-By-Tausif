import os
import webbrowser

class AutomationAgent:

    def __init__(self):
        print("[AutomationAgent] Ready")

    def open_website(self, url):

        webbrowser.open(url)

        return f"Opened {url}"

    def open_notepad(self):

        os.system("notepad")

        return "Notepad opened"

    def open_calculator(self):

        os.system("calc")

        return "Calculator opened"