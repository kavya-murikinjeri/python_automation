import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait


@pytest.fixture(scope="class")
def setup(request,browser, url):
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "edge":
        driver = webdriver.Edge()
    elif browser == "ff":
        driver = webdriver.firefox()
    else:
        print("provide a valid browser")
    
    driver.implicitly_wait(10)
    request.cls.driver=driver
    driver.get(url)
    driver.maximize_window()
    yield
    driver.close()

def pytest_addoption(parser):
    parser.addoption("--browser")
    parser.addoption("--url")
@pytest.fixture(scope="class", autouse=True)
def browser(request):
    return request.config.getoption("--browser")
@pytest.fixture(scope="class", autouse=True)
def url(request):
    return request.config.getoption("--url")