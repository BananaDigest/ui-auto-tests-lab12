import pytest
import allure
import os
from pages.login_page import LoginPage


@pytest.mark.asyncio
@allure.title("Successful login test")
async def test_successful_login(page):
    login = LoginPage(page)

    with allure.step("Open login page"):
        await login.open()

    with allure.step("Enter valid credentials"):
        await login.login("tomsmith", "SuperSecretPassword!")

    with allure.step("Verify success message"):
        message = await login.get_flash_message()
        assert "secure area" in message

    with allure.step("Take screenshot after login"):
        os.makedirs("screenshots", exist_ok=True)
        screenshot = await page.screenshot(path="screenshots/login_success.png")
        allure.attach(
            screenshot,
            name="login_success",
            attachment_type=allure.attachment_type.PNG,
        )


@pytest.mark.asyncio
@allure.title("Failed login with wrong password")
async def test_failed_login_wrong_password(page):
    login = LoginPage(page)

    with allure.step("Open login page"):
        await login.open()

    with allure.step("Enter invalid password"):
        await login.login("tomsmith", "WrongPassword")

    with allure.step("Verify error message"):
        message = await login.get_flash_message()
        assert "Your password is invalid!" in message

    with allure.step("Take screenshot of error"):
        os.makedirs("screenshots", exist_ok=True)
        screenshot = await page.screenshot(path="screenshots/login_fail.png")
        allure.attach(
            screenshot,
            name="login_fail",
            attachment_type=allure.attachment_type.PNG,
        )


@pytest.mark.asyncio
@allure.title("Failed login with wrong username")
async def test_failed_login_wrong_username(page):
    login = LoginPage(page)

    with allure.step("Open login page"):
        await login.open()

    with allure.step("Enter invalid username"):
        await login.login("invaliduser", "SuperSecretPassword!")

    with allure.step("Verify error message"):
        message = await login.get_flash_message()
        assert "Your username is invalid!" in message
