import pytest
from playwright.sync_api import Playwright

URL = "https://www.saucedemo.com"
USER_AGENT = "Mozilla/5.0 (Linux; Android 13; SM-G981B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Mobile Safari/537.36"
MOBILE_DEVICE = "Pixel 7"


@pytest.fixture
def set_up(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False, args=['--start-maximized'], slow_mo=500)
    page = browser.new_page(no_viewport=True)
    page.wait_for_load_state(state="load")
    page.goto(URL)
    yield page
    page.close()
    browser.close()


@pytest.fixture
def set_up_mweb(playwright: Playwright):
    device = playwright.devices[MOBILE_DEVICE].copy()
    device["viewport"] = {"width": 500, "height": 600}
    browser = playwright.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context(**device)
    page = context.new_page()
    page.goto(URL)
    page.wait_for_load_state(state="load", timeout=20000)
    yield page
    context.close()
    page.close()
    browser.close()
