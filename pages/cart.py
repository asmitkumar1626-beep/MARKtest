from selenium.webdriver.common.by import By
from utilities.base_page import Basepage


class Cart(Basepage):
    CART=(By.XPATH,"//a[@class='shopping_cart_link']")
    checkout=(By.XPATH,"//button[@id='checkout']")
    cart_items=(By.CLASS_NAME,"cart_item")

    def cart(self):
        self.jsclick(self.CART)
        items = self.driver.find_elements(By.XPATH, "//div[@class='cart_list']//div[@class='cart_item']")
        for i in items:
            print(i.text)
    def get_cart_count(self):
        return len(self.driver.find_elements(*self.cart_items))
    def check_out(self):
        self.jsclick(self.checkout)