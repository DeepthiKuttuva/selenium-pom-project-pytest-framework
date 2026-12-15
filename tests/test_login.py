import time
from pages.loginPage import LoginPage
def test_login(driver,base_url,credentials):
    print(base_url,credentials)
    login = LoginPage(driver)
    # login.load()
    # login.login(username="standard_user",password="secret_sauce")
    login.load(base_url)
    login.login(credentials["username"],credentials["password"])
    time.sleep(5)
    assert "wrong_url" in driver.current_url,"login fails-URL Does not match"