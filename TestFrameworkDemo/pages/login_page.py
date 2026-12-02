from selenium.webdriver.common.by import By
import time
from pages.launch_page import LaunchPage
from base.base_driver import BaseDriver

class LoginPage(BaseDriver):

    # Locators
    myAccountXpath = "//span[normalize-space()='My Account']"
    loginTabXpath = "//ul[@class='dropdown-menu dropdown-menu-right']//a[normalize-space()='Login']"
    userNameXpath = "//input[@id='input-email']"
    passwordXpath = "//input[@id='input-password']"
    loginButtonXpath = "//input[@value='Login']"
    errorXpath = "//div[@class='alert alert-danger alert-dismissible']"

    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver

    def getmyAccount(self):
        return self.wait_until_element_is_clickable(By.XPATH,self.myAccountXpath)
    
    def clickMyAccount(self):
        self.getmyAccount().click()
        time.sleep(2)

    def getLoginTab(self):
        return self.wait_until_element_is_clickable(By.XPATH,self.loginTabXpath)
    
    def clickLoginTab(self):
        self.getLoginTab().click()

    def getUserNameField(self):
        return self.wait_until_element_is_clickable(By.XPATH,self.userNameXpath)
    
    def sendUserName(self, username):
        self.getUserNameField().send_keys(username)

    def getPasswordField(self):
        return self.wait_until_element_is_clickable(By.XPATH,self.passwordXpath)
    
    def sendPassword(self, password):
        self.getPasswordField().send_keys(password)

    def getLoginButton(self):
        return self.wait_until_element_is_clickable(By.XPATH,self.loginButtonXpath)
    
    def clcikLoginButton(self):
        self.getLoginButton().click()
        

    def getErrorXpath(self):
        return self.wait_until_element_is_visible(By.XPATH,self.errorXpath)
    
    def findErrorMessage(self):
        error_message = self.getErrorXpath().text
        if error_message:
            print("Login failed!")
            print("Error Message: ",error_message)
            # Take screenshot
            self.driver.save_screenshot("login_failed.png")
            print("Screenshot save: login_failed.png")
                    
        else:
            print("Login successfull")

    # def loginPage(self, username, password):
    #     self.wait_until_element_is_clickable(By.XPATH,self.myAccountXpath).click()
    #     time.sleep(3)
    #     login_selection = self.wait_until_element_is_clickable(By.XPATH,self.loginTabXpath).click()
    #     username_field=self.wait_until_element_is_clickable(By.XPATH,self.userNameXpath)
    #     username_field.send_keys(username)
    #     password_field=self.wait_until_element_is_clickable(By.XPATH,self.passwordXpath)
        
    #     password_field.send_keys(password)
    #     login_button = self.wait_until_element_is_clickable(By.XPATH,self.loginButtonXpath).click()
    #     # time.sleep(2)
        
    #     #checking login
    #     error = self.wait_until_element_is_visible(By.XPATH,self.errorXpath)
    #     error_message=error.text
        
    #     if error_message:
    #         print("Login failed!")
    #         print("Error Message: ",error_message)
    #         # Take screenshot
    #         self.driver.save_screenshot("login_failed.png")
    #         print("Screenshot save: login_failed.png")
                    
    #     else:
    #         print("Login successfull")