# from selenium.webdriver.common.by import By
# from pages.basePage import Basepage
# class LoginPage(Basepage):#INHEREDITED FROM BASEPAGE
#     #Create username,password, login variables to locate the locators
#     USERNAME = (By.ID,'user-name')
#     PASSWORD = (By.ID,'password')
#     LOGIN_BUTTON = (By.ID,'login-button')
#     def load(self,base_url:str):    
#       self.open(base_url) #open method taken from base page
#     def login(self,username:str,password:str):
#       self.type(self.USERNAME,username) #type method taken from basepage
#       self.type(self.PASSWORD,password)
#       self.click(self.LOGIN_BUTTON) #click method taken frm basepage
from selenium.webdriver.common.by import By
from pages.basePage import Basepage


class LoginPage(Basepage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def load(self, url):
        self.open(url)

    def login(self, username: str, password: str):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)