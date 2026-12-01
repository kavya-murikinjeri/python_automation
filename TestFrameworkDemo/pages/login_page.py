from selenium.webdriver.common.by import By
import time
from pages.launch_page import LaunchPage
from base.base_driver import BaseDriver

class LoginPage(BaseDriver):
    # Locators
    myAccountXpath = "//span[normalize-space()='My Account']"
    loginTabXpath = "//ul[@class='dropdown-menu dropdown-menu-right']//a[normalize-space()='Login']"
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        # self.wait=wait
    def loginPage(self, username, password):
        self.wait_until_element_is_clickable(By.XPATH,self.myAccountXpath).click()
        time.sleep(3)
        login_selection = self.wait_until_element_is_clickable(By.XPATH,self.loginTabXpath).click()
        username_field=self.wait_until_element_is_clickable(By.XPATH,"//input[@id='input-email']")
                # username.click()
        username_field.send_keys(username)
        password_field=self.wait_until_element_is_clickable(By.XPATH,"//input[@id='input-password']")
        # password.click()
        password_field.send_keys(password)
        login_button = self.wait_until_element_is_clickable(By.XPATH,"//input[@value='Login']").click()
        # time.sleep(2)
        
        #checking login
        error = self.wait_until_element_is_visible(By.XPATH,"//div[@class='alert alert-danger alert-dismissible']")
        error_message=error.text
        
        if error_message:
            print("Login failed!")
            print("Error Message: ",error_message)
            # Take screenshot
            self.driver.save_screenshot("login_failed.png")
            print("Screenshot save: login_failed.png")
                    
        else:
            print("Login successfull")