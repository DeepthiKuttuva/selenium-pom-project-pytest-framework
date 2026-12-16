from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.basePage import Basepage


class InventoryPage(Basepage):
    LOGO = (By.CLASS_NAME, "app_logo")
    TITLE = (By.CLASS_NAME, "title")
    PRODUCT_LIST = (By.ID, "inventory_container")

    def is_loaded(self):
        self.wait.until(EC.url_contains("inventory.html"))
        return self.is_visible(self.PRODUCT_LIST)

    def logo_text(self):
        return self.text_of(self.LOGO)

    def title_text(self):
        return self.text_of(self.TITLE)