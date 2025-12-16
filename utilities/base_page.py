from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Basepage:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,10)
    def type(self,locator,text):
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(text)
    def click(self,locator):
        self.wait.until(EC.element_to_be_clickable(locator))
    def jsclick(self,locator):
        ele=self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();",ele)
    def jsscroll(self,locator):
        ele=self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click;",ele)