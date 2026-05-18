import pytest
import allure
import os
from pages.windows_page import WindowsPage


@pytest.mark.asyncio
@allure.title("New window - open, verify and close")
async def test_new_window(page):
    windows = WindowsPage(page)

    with allure.step("Open windows page"):
        await windows.open()

    with allure.step("Click link to open new window"):
        async with page.context.expect_page() as page_event:
            await windows.click_new_window_link()
        new_page = await page_event.value

    with allure.step("Wait for new page to load"):
        await new_page.wait_for_load_state()

    with allure.step("Verify new window URL"):
        assert "windows/new" in new_page.url

    with allure.step("Verify new window content"):
        heading = await new_page.locator("h3").text_content()
        assert "New Window" in heading

    with allure.step("Take screenshot of new window"):
        os.makedirs("screenshots", exist_ok=True)
        screenshot = await new_page.screenshot(path="screenshots/new_window.png")
        allure.attach(
            screenshot,
            name="new_window",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Close new window"):
        await new_page.close()

    with allure.step("Verify original page is still open"):
        assert "windows" in page.url
        title = await page.title()
        assert title == "The Internet"
