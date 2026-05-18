import pytest
import allure
import os


@pytest.mark.asyncio
@allure.title("Home page - verify title, URL and welcome text")
async def test_home_page(page):
    with allure.step("Open home page"):
        await page.goto("https://the-internet.herokuapp.com")

    with allure.step("Verify page title"):
        title = await page.title()
        assert title == "The Internet"

    with allure.step("Verify page URL"):
        assert page.url == "https://the-internet.herokuapp.com/"

    with allure.step("Verify welcome text is present"):
        heading = page.locator("h1")
        text = await heading.text_content()
        assert "Welcome to the-internet" in text

    with allure.step("Take screenshot of home page"):
        os.makedirs("screenshots", exist_ok=True)
        screenshot = await page.screenshot(path="screenshots/home.png")
        allure.attach(
            screenshot,
            name="home_page",
            attachment_type=allure.attachment_type.PNG,
        )
