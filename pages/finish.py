from selenium.webdriver.common.by import By
from utilities.base_page import Basepage
class Finish(Basepage):
    finish=(By.XPATH,"//button[@id='finish']")


    def finish_butt(self):
        self.jsclick(self.finish)
        #assert