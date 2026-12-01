import pytest
from pages.launch_page import LaunchPage
from pages.login_page import LoginPage
from pages.shopping_cart_page import ShoppingCart
from pages.products_page import Prooducts
@pytest.mark.usefixtures("setup")
class TestCheckout():
    def testCheckout(self):
        lp = LaunchPage(self.driver)
        lp.clickMyAccount()
        lp.clickRegisterTab()
        # lop=LoginPage(self.driver)
        # lop.loginPage("abcd@gmail.com","1234s6")
        # p=Prooducts(self.driver)
        # p.productSelection("Phones & PDAs")
        # p.productAddition("iPhone")
        # sc=ShoppingCart(self.driver)
        # sc.shoppingCart()
            
        
        

