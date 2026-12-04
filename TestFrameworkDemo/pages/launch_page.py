from selenium.webdriver.common.by import By
import time
from base.base_driver import BaseDriver

class LaunchPage(BaseDriver):

    # Locators
    MY_ACCOUNT = "//span[normalize-space()='My Account']"
    REGISTER_TAB = "//ul[@class='dropdown-menu dropdown-menu-right']//a[normalize-space()='Register']"

    def __init__(self, driver):
        super().__init__(driver)
        self.driver=driver
        
    def getmyAccount(self):
        return self.wait_until_element_is_clickable(By.XPATH,self.MY_ACCOUNT)
    
    def clickMyAccount(self):
        self.getmyAccount().click()


    def getRegisterTab(self):
        return self.wait_until_element_is_clickable(By.XPATH,self.REGISTER_TAB)
    
    def clickRegisterTab(self):
        self.getRegisterTab().click()

    def registerNewUser(self):
        self.clickMyAccount()
        self.clickRegisterTab()

        
   
        