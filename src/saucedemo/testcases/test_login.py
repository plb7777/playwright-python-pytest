import allure

from src.saucedemo.locators import login, purchase_product
from src.utils import utility
from src.utils.utility import assert_message


@allure.story("smoke", "negative")
def test_login_testdata(set_up):
    page = set_up
    test_data = utility.read_test_data_from_json('src/saucedemo/testdata/testdata.json')

    for data in test_data:
        username = data['username']
        password = data['password']
        expected_message = data.get('message', None)
        with (allure.step(f"Attempting login with username: {username}")):
            user = page.locator(login.USERNAME_TEXTBOX)
            user.clear()
            user.type(username)
            passwd = page.locator(login.PASSWORD_TEXTBOX)
            passwd.clear()
            passwd.type(password)
            page.locator(login.LOGIN_BUTTON).click()

            if expected_message:
                error_message = page.locator(login.ERROR_MESSAGE_TEXT).inner_text()
                assert_message(page, error_message == expected_message,
                               f"Expected error message: '{expected_message}', but got: {error_message}")
                success_message = f"Login failed as expected for {username}."
            else:
                page.locator(purchase_product.INVENTORY_LIST).wait_for(timeout=5000)
                success_message = f"Login successful for {username}, inventory page loaded."

            allure.attach(success_message, name="Test Result", attachment_type=allure.attachment_type.TEXT)
            allure.attach(page.screenshot(), name=f"Screenshot for {username}",
                          attachment_type=allure.attachment_type.PNG)


