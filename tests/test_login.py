import time
from pages.loginPage import LoginPage
from pages.inventoryPage import InventoryPage
def test_login(driver,base_url,credentials):
    print(base_url,credentials)
    login = LoginPage(driver)
    # login.load()
    # login.login(username="standard_user",password="secret_sauce")
    login.load(base_url)
    login.login(credentials["username"],credentials["password"])
    time.sleep(5)
    home = InventoryPage(driver)
    assert home.is_loaded()
    assert home.logo_text() == "Swag Labs"
    assert home.title_text() == "Products"