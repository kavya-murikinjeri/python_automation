from selenium.webdriver.common.by import By
import time
from pages.launch_page import LaunchPage
from base.base_driver import BaseDriver


class Prooducts(BaseDriver):

    # Locators
    itemsListXpath = "//ul[@class='nav navbar-nav']/li"
    productsXpath = "(//div[@class='row'])[4]/div//h4"
    requiredProductXpath = "//body[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[2]/div[2]/button[1]/span[1]"

    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver

    def getProductsCategory(self):
        return self.wait_for_presence_of_all_elements(By.XPATH,self.itemsListXpath)
    
    def productCategorySelection(self, category_name):
        print(len(self.getProductsCategory()))
        for item in self.getProductsCategory():
            if item.text == category_name:
                item.click()
                break
        time.sleep(3)

    def getProductsXpath(self):
        return self.wait_for_presence_of_all_elements(By.XPATH,self.productsXpath)
    
    def addProductsToCart(self, product_name):
        for product in self.getProductsXpath():
            if product.text == product_name:
                self.wait_until_element_is_clickable(By.XPATH,self.requiredProductXpath).click()
                break
        time.sleep(3)





    
    # def productSelection(self, category_name):
    #     items_list=self.wait_for_presence_of_all_elements(By.XPATH,self.itemsListXpath)
    #     print(len(items_list))
    #     for item in items_list:
    #         if item.text == category_name:
    #             item.click()
    #             break
    #     time.sleep(2)
    # def productAddition(self, product_name ):
    #     products=self.wait_for_presence_of_all_elements(By.XPATH,self.productsXpath)
    #     for product in products:
    #         if product.text == product_name:
    #             self.wait_until_element_is_clickable(By.XPATH,self.requiredProductXpath).click()
    #             break
    #     time.sleep(3)