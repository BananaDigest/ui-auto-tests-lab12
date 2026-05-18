import pytest
import allure
import os
from pages.checkboxes_page import CheckboxesPage


@pytest.mark.asyncio
@allure.title("Checkboxes - check, uncheck and verify state")
async def test_checkboxes(page):
    cb_page = CheckboxesPage(page)

    with allure.step("Open checkboxes page"):
        await cb_page.open()

    with allure.step("Check first checkbox"):
        await cb_page.check(0)
        assert await cb_page.is_checked(0)

    with allure.step("Uncheck second checkbox"):
        await cb_page.uncheck(1)
        assert not await cb_page.is_checked(1)

    with allure.step("Verify first checkbox is still checked"):
        assert await cb_page.is_checked(0)

    with allure.step("Uncheck first checkbox"):
        await cb_page.uncheck(0)
        assert not await cb_page.is_checked(0)

    with allure.step("Check second checkbox"):
        await cb_page.check(1)
        assert await cb_page.is_checked(1)

    with allure.step("Take screenshot of checkboxes"):
        os.makedirs("screenshots", exist_ok=True)
        screenshot = await page.screenshot(path="screenshots/checkboxes.png")
        allure.attach(
            screenshot,
            name="checkboxes_state",
            attachment_type=allure.attachment_type.PNG,
        )
