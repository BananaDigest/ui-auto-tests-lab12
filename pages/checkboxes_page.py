BASE_URL = "https://the-internet.herokuapp.com"


class CheckboxesPage:
    URL = f"{BASE_URL}/checkboxes"

    def __init__(self, page):
        self.page = page
        self.checkboxes = page.locator("input[type='checkbox']")

    async def open(self):
        await self.page.goto(self.URL)

    def get_checkbox(self, index):
        return self.checkboxes.nth(index)

    async def check(self, index):
        await self.get_checkbox(index).check()

    async def uncheck(self, index):
        await self.get_checkbox(index).uncheck()

    async def is_checked(self, index):
        return await self.get_checkbox(index).is_checked()
