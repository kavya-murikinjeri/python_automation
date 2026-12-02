import pytest
from pages.launch_page import LaunchPage
from pages.login_page import LoginPage
from pages.shopping_cart_page import ShoppingCart
from pages.products_page import Prooducts
@pytest.mark.usefixtures("setup")
class TestCheckout():
    def testCheckout(self):
        # lp = LaunchPage(self.driver)
        # lp.clickMyAccount()
        # lp.clickRegisterTab()
        lop=LoginPage(self.driver)
        lop.clickMyAccount()
        lop.clickLoginTab()
        lop.sendUserName("kavya123@gmail.com")
        lop.sendUserName("123#456")
        lop.clcikLoginButton()
        lop.findErrorMessage()
        p=Prooducts(self.driver)
        p.productCategorySelection("Phones & PDAs")
        p.addProductsToCart("iPhone")
        # p.productSelection("Phones & PDAs")
        # p.productAddition("iPhone")
        sc=ShoppingCart(self.driver)
        sc.clickCartOption()
        sc.clickCheckoutOption()
        # sc.shoppingCart()
        
            
        
        

