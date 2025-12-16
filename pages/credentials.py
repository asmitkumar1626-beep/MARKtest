from selenium.webdriver.common.by import By
from utilities.base_page import Basepage

class Cred(Basepage):
    name=(By.XPATH,"//input[@id='first-name']")
    lastname=(By.XPATH,"//input[@id='last-name']")
    zipcode=(By.XPATH,"//input[@id='postal-code']")
    con_butt=(By.XPATH,"//input[@id='continue']")

    def credentials(self,name,lname,zipcode):
        self.type(self.name,name)
        self.type(self.lastname,lname)
        self.type(self.zipcode,zipcode)
        self.jsclick(self.con_butt)