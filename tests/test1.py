
from pages.login import Login
from pages.dashboard import Dash
from pages.cart import Cart
from pages.credentials import Cred
from pages.finish import Finish

def test(driver):
    driver.get("https://www.saucedemo.com/")

    login=Login(driver)
    login.login("standard_user","secret_sauce")
    dashboard=Dash(driver)
    dashboard.dasboard()
    cart=Cart(driver)
    cart.cart()
    assert cart.get_cart_count()==3

    cart.check_out()
    credentials=Cred(driver)
    credentials.credentials("asmir","gubba","78785")
    finish=Finish(driver)
    finish.finish_butt()
    assert "Thank you for your order!" in driver.page_source
    print("Thank you for your order!")