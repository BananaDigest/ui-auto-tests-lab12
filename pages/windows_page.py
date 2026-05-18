BASE_URL = "https://the-internet.herokuapp.com"


class WindowsPage:
    URL = f"{BASE_URL}/windows"

    def __init__(self, page):
        self.page = page
        self.click_here_link = page.locator("a[href='/windows/new']")

    async def open(self):
        await self.page.goto(self.URL)

    async def click_new_window_link(self):
        await self.click_here_link.click()
