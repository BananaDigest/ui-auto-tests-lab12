import pytest
import allure
import os


@pytest.mark.asyncio
@allure.title("Screenshot - home page")
async def test_screenshot_home(page):
    with allure.step("Open home page"):
        await page.goto("https://the-internet.herokuapp.com")

    with allure.step("Take screenshot"):
        os.makedirs("screenshots", exist_ok=True)
        screenshot = await page.screenshot(path="screenshots/home.png")
        allure.attach(
            screenshot,
            name="home_page",
            attachment_type=allure.attachment_type.PNG,
        )


@pytest.mark.asyncio
@allure.title("Screenshot - after login")
async def test_screenshot_after_login(page):
    with allure.step("Open login page"):
        await page.goto("https://the-internet.herokuapp.com/login")

    with allure.step("Perform login"):
        await page.fill("#username", "tomsmith")
        await page.fill("#password", "SuperSecretPassword!")
        await page.click("button[type='submit']")

    with allure.step("Take screenshot after login"):
        os.makedirs("screenshots", exist_ok=True)
        screenshot = await page.screenshot(path="screenshots/after_login.png")
        allure.attach(
            screenshot,
            name="after_login",
            attachment_type=allure.attachment_type.PNG,
        )


@pytest.mark.asyncio
@allure.title("Screenshot - new window tab")
async def test_screenshot_new_tab(page):
    with allure.step("Open windows page"):
        await page.goto("https://the-internet.herokuapp.com/windows")

    with allure.step("Open new tab"):
        async with page.context.expect_page() as page_event:
            await page.click("a[href='/windows/new']")
        new_page = await page_event.value
        await new_page.wait_for_load_state()

    with allure.step("Take screenshot of new tab"):
        os.makedirs("screenshots", exist_ok=True)
        screenshot = await new_page.screenshot(path="screenshots/new_tab.png")
        allure.attach(
            screenshot,
            name="new_tab",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Close new tab"):
        await new_page.close()
