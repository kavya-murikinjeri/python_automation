from selenium.webdriver.common.by import By
from base.base_driver import BaseDriver
import time

class ShoppingCart(BaseDriver):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        # self.wait=wait
    def shoppingCart(self):
            # cart total
            cart=self.wait_until_element_is_clickable(By.XPATH,"//span[@id='cart-total']")
            print(cart.text)
            cart.click()

            #Checkout
            checkout = self.wait_until_element_is_clickable(By.XPATH,"//strong[normalize-space()='Checkout']").click()
            time.sleep(3)
        