import pytest
import allure
from pages.alerts_page import AlertsPage


@pytest.mark.asyncio
@allure.title("JS Alert - accept and verify result")
async def test_js_alert_accept(page):
    alerts = AlertsPage(page)

    with allure.step("Open alerts page"):
        await alerts.open()

    with allure.step("Register dialog handler (accept)"):
        async def handle_dialog(dialog):
            allure.attach(
                dialog.message,
                name="alert_text",
                attachment_type=allure.attachment_type.TEXT,
            )
            await dialog.accept()

        page.on("dialog", handle_dialog)

    with allure.step("Click JS Alert button"):
        await alerts.click_alert()

    with allure.step("Verify result message"):
        result = await alerts.get_result_text()
        assert result == "You successfully clicked an alert"


@pytest.mark.asyncio
@allure.title("JS Confirm - dismiss and verify result")
async def test_js_confirm_dismiss(page):
    alerts = AlertsPage(page)

    with allure.step("Open alerts page"):
        await alerts.open()

    with allure.step("Register dialog handler (dismiss)"):
        async def handle_dialog(dialog):
            allure.attach(
                dialog.message,
                name="confirm_text",
                attachment_type=allure.attachment_type.TEXT,
            )
            await dialog.dismiss()

        page.on("dialog", handle_dialog)

    with allure.step("Click JS Confirm button"):
        await alerts.click_confirm()

    with allure.step("Verify result message"):
        result = await alerts.get_result_text()
        assert result == "You clicked: Cancel"


@pytest.mark.asyncio
@allure.title("JS Confirm - accept and verify result")
async def test_js_confirm_accept(page):
    alerts = AlertsPage(page)

    with allure.step("Open alerts page"):
        await alerts.open()

    with allure.step("Register dialog handler (accept)"):
        async def handle_dialog(dialog):
            await dialog.accept()

        page.on("dialog", handle_dialog)

    with allure.step("Click JS Confirm button"):
        await alerts.click_confirm()

    with allure.step("Verify result message"):
        result = await alerts.get_result_text()
        assert result == "You clicked: Ok"


@pytest.mark.asyncio
@allure.title("JS Prompt - enter text and verify result")
async def test_js_prompt(page):
    alerts = AlertsPage(page)

    with allure.step("Open alerts page"):
        await alerts.open()

    with allure.step("Register dialog handler (enter text)"):
        async def handle_dialog(dialog):
            await dialog.accept("Hello Playwright")

        page.on("dialog", handle_dialog)

    with allure.step("Click JS Prompt button"):
        await alerts.click_prompt()

    with allure.step("Verify result message"):
        result = await alerts.get_result_text()
        assert result == "You entered: Hello Playwright"
