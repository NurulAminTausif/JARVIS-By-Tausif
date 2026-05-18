from playwright.sync_api import sync_playwright


class BrowserAgent:

    def __init__(self):

        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.launch(
            channel="msedge",
            headless=False
        )

        self.page = self.browser.new_page()

    def open_website(self, url):

        self.page.goto(url)

        return f"Opened {url}"

    def google_search(self, query):

        self.page.goto("https://www.google.com")

        self.page.fill("textarea", query)

        self.page.keyboard.press("Enter")

        return f"Searched for {query}"

    def youtube_search(self, query):

        self.page.goto("https://www.youtube.com")

        self.page.fill("input#search", query)

        self.page.keyboard.press("Enter")

        return f"YouTube search completed"

    def click_text(self, text):

        self.page.get_by_text(text).click()

        return f"Clicked {text}"

    def type_text(self, selector, text):

        self.page.fill(selector, text)

        return "Typed successfully"

    def screenshot(self, path="browser.png"):

        self.page.screenshot(path=path)

        return f"Saved screenshot to {path}"

    def close(self):

        self.browser.close()

        self.playwright.stop()