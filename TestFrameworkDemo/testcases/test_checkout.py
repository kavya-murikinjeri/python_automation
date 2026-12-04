import pytest
import pytest_check as check
from pages.launch_page import LaunchPage
from pages.login_page import LoginPage
from pages.shopping_cart_page import ShoppingCart
from pages.products_page import Prooducts
@pytest.mark.usefixtures("setup")
class TestCheckout():

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.lp = LaunchPage(self.driver)
        self.lop=LoginPage(self.driver)
        self.p=Prooducts(self.driver)
        self.sc=ShoppingCart(self.driver)

    def testCheckout1(self):
        self.lp.registerNewUser()
        self.lop.loginPage("kavya123@gmail.com","123#456")
        self.p.addToCart("Phones & PDAs","iPhone")
        self.sc.productsCheckout()

    def testCheckout2(self):
            check.equal(1+3,9)
            check.equal(3+4,7)
            check.equal(1+2,4)
            print("All assertions executed")

    def testCheckout3(self):
         check.equal(10 + 9,15)
        
            
        
        

