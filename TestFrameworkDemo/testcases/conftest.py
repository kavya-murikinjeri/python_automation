import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains

@pytest.fixture(scope="class")
def setup(request):
    driver = webdriver.Chrome()
    # wait=WebDriverWait(driver,20)
    driver.implicitly_wait(10)
    ac=ActionChains(driver)
    request.cls.driver=driver
    # request.cls.wait=wait
    request.cls.ac=ac
    driver.get("https://tutorialsninja.com/demo/")
    driver.maximize_window()
    yield
    driver.close()