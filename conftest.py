import pytest
import pytest_asyncio
import allure
import os
from playwright.async_api import async_playwright


@pytest_asyncio.fixture
async def page(request):
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(headless=True)
        context = await browser.new_context()

        # Увімкнення tracing
        await context.tracing.start(screenshots=True, snapshots=True)

        page = await context.new_page()
        yield page

        # Збереження trace
        test_name = request.node.name
        os.makedirs("traces", exist_ok=True)
        trace_path = f"traces/{test_name}.zip"
        await context.tracing.stop(path=trace_path)

        # Прикріплення trace до Allure
        if os.path.exists(trace_path):
            with open(trace_path, "rb") as f:
                allure.attach(
                    f.read(),
                    name=f"trace_{test_name}",
                    attachment_type=allure.attachment_type.TEXT,
                    extension="zip",
                )

        await browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """Автоматичний screenshot при падінні тесту."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            import asyncio

            loop = asyncio.get_event_loop()
            screenshot = loop.run_until_complete(page.screenshot())
            allure.attach(
                screenshot,
                name="failure_screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
