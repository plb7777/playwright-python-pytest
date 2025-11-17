import allure

from src.saucedemo.locators import login, purchase_product
from src.utils.utility import assert_message, get_screenshot, read_test_data_from_json


@allure.story("smoke")
def test_purchase_product(set_up):
    page = set_up
    test_data = read_test_data_from_json('src/saucedemo/testdata/testdata.json')

    # login
    data = test_data[3]
    username = data["username"]
    password = data["password"]

    with (allure.step(f"Attempting login with username: {username}")):
        page.locator(login.USERNAME_TEXTBOX).type(username)
        page.locator(login.PASSWORD_TEXTBOX).type(password)
        page.locator(login.LOGIN_BUTTON).click()

    data = test_data[4]
    products = data["products"]
    num = int(products)

    with allure.step(f"Selecting products: {num}"):
        items = page.query_selector_all(purchase_product.ADD_TO_CART_BUTTONS)
        total = len(items)
        if total < num:
            num = total
        for i in range(num):
            items[i].click()
        page.locator(purchase_product.CART_ICON).click()

    with (allure.step("Checkout")):
        page.locator(purchase_product.CHECKOUT_BUTTON).click()

    firstname = data["firstname"]
    lastname = data["lastname"]
    zipcode = data["zipcode"]
    with (allure.step(f"Adding personal information firstname: {firstname}, lastname: {lastname} and zipcode: {zipcode}")):
        page.locator(purchase_product.FIRSTNAME_TEXTBOX).type(firstname)
        page.locator(purchase_product.LASTNAME_TEXTBOX).type(lastname)
        page.locator(purchase_product.ZIPCODE_TEXTBOX).type(zipcode)
        page.locator(purchase_product.CONTINUE_BUTTON).click()

    with (allure.step("Finish purchase")):
        page.locator(purchase_product.FINISH_BUTTON).click()

    thank_you = data["msg_thank_you"]
    order_status = data["msg_order_status"]
    with (allure.step(f"Validate thank you message: {thank_you} and order status: {order_status}")):
        thank_you_message = page.locator(purchase_product.THANK_YOU_TEXT).inner_text()
        assert_message(page, thank_you_message == thank_you,
                       f"Expected error message: '{thank_you}', but got: {thank_you_message}")
        order_status_message = page.locator(purchase_product.ORDER_STATUS_TEXT).inner_text()
        assert_message(page, order_status_message == order_status,
                       f"Expected error message: '{order_status}', but got: {order_status_message}")
        success_message = "Thank you and Order status messages are validated successfully"

    allure.attach(success_message, name="Test Result", attachment_type=allure.attachment_type.TEXT)
    allure.attach(get_screenshot(page), name=f"Screenshot for {success_message}", attachment_type=allure.attachment_type.PNG)



