BASE_URL = "https://the-internet.herokuapp.com"


class AlertsPage:
    URL = f"{BASE_URL}/javascript_alerts"

    def __init__(self, page):
        self.page = page
        self.alert_btn = page.locator("button[onclick='jsAlert()']")
        self.confirm_btn = page.locator("button[onclick='jsConfirm()']")
        self.prompt_btn = page.locator("button[onclick='jsPrompt()']")
        self.result = page.locator("#result")

    async def open(self):
        await self.page.goto(self.URL)

    async def click_alert(self):
        await self.alert_btn.click()

    async def click_confirm(self):
        await self.confirm_btn.click()

    async def click_prompt(self):
        await self.prompt_btn.click()

    async def get_result_text(self):
        return await self.result.text_content()
