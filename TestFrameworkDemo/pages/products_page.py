from selenium.webdriver.common.by import By
import time
from pages.launch_page import LaunchPage
from base.base_driver import BaseDriver


class Prooducts(BaseDriver):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        # self.wait=wait
    def productSelection(self, category_name):
        items_list=self.wait_for_presence_of_all_elements(By.XPATH,"//ul[@class='nav navbar-nav']/li")
        print(len(items_list))
        for item in items_list:
            if item.text == category_name:
                item.click()
                break
        time.sleep(2)
    def productAddition(self, product_name ):
        products=self.wait_for_presence_of_all_elements(By.XPATH,"(//div[@class='row'])[4]/div//h4")
        for product in products:
            if product.text == product_name:
                self.wait_until_element_is_clickable(By.XPATH,"//body[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[2]/div[2]/button[1]/span[1]").click()
                break
        time.sleep(3)