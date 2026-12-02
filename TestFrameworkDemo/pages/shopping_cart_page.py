from selenium.webdriver.common.by import By
from base.base_driver import BaseDriver
import time

class ShoppingCart(BaseDriver):

    # Locators
    cartXpath = "//span[@id='cart-total']"
    checkoutXpath = "//strong[normalize-space()='Checkout']"

    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver

    def getCartXpath(self):
        return self.wait_until_element_is_clickable(By.XPATH,self.cartXpath)
    def clickCartOption(self):
        print(self.getCartXpath().text)
        self.getCartXpath().click()

    def getCheckOutOption(self):
        return self.wait_until_element_is_clickable(By.XPATH,self.checkoutXpath)
    def clickCheckoutOption(self):
        self.getCheckOutOption().click()
        time.sleep(3)



        
    # def shoppingCart(self):
    #         # cart total
    #         cart=self.wait_until_element_is_clickable(By.XPATH,self.cartXpath)
    #         print(cart.text)
    #         cart.click()

    #         #Checkout
    #         checkout = self.wait_until_element_is_clickable(By.XPATH,self.checkoutXpath).click()
    #         time.sleep(3)
        