import allure
import json


def assert_message(page, condition, message):
    if condition:
        assert True
    else:
        print(message)
        allure.attach(get_screenshot(page), name='error.png', attachment_type=allure.attachment_type.PNG)
        assert False


def get_screenshot(page):
    return page.screenshot(type='png', full_page=True)


def click(element):
    print("Clicked on " + get_element_name(element))
    element.click()


def hover(element):
    print("Hovered on " + get_element_name(element))
    element.hover()


def get_element_name(element):
    name = element.inner_text()
    return name


def wait_until_visible(page, locator, timeout):
    page.locator(locator).wait_for(state="visible", timeout=timeout)


def wait_until_invisible(page, locator, timeout):
    page.locator(locator).wait_for(state="hidden", timeout=timeout)


def generate_report():
    script = "allure/bin/allure.bat serve allure-results"


def get_value_from_json(path, key):
    try:
        with open(path, 'r') as file:
            data = json.load(file)
            return data.get(key)
    except FileNotFoundError:
        print(f"File not found: {path}")
    except json.JSONDecodeError:
        print("Invalid JSON format.")
    return None


def read_test_data_from_json(file_path):
    with open(file_path, 'r') as f:
        return json.load(f)


