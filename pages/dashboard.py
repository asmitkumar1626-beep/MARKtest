import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from utilities.base_page import Basepage

class Dash(Basepage):
    ADD1=(By.ID,"add-to-cart-sauce-labs-backpack")
    ADD2=(By.ID,"add-to-cart-sauce-labs-bike-light")

    ADD3=(By.ID,"add-to-cart-test.allthethings()-t-shirt-(red)")

    def dasboard(self):
        self.jsclick(self.ADD1)
        self.jsclick(self.ADD2)
        ele=self.driver.find_element(By.XPATH,"//select[@class='product_sort_container']")
        select=Select(ele)
        select.select_by_visible_text("Price (low to high)")
        self.jsclick(self.ADD3)


