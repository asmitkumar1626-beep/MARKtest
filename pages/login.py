from selenium.webdriver.common.by import By
from utilities.base_page import Basepage
class Login(Basepage):
    USERNAME=(By.XPATH,"//input[@id='user-name']")
    PASSWORD=(By.XPATH,"//input[@id='password']")
    LOGIN=(By.XPATH,"//input[@id='login-button']")

    def login(self,username,password):
        self.type(self.USERNAME,username)
        self.type(self.PASSWORD,password)
        self.jsclick(self.LOGIN)