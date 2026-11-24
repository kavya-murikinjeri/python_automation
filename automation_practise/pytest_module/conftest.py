import pytest

@pytest.fixture(scope="session",autouse=True)
def browser_setup(browser):
    if browser == "chrome":
        print("Launch chrome")
    elif browser =="Edge":
        print("Launch Edge")
    else:
        print("Invalid browser")
    
    print("Login")
    print("Browse products")
    yield
    print("Logout")
    print("Close browser")

def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture(scope="session", autouse=True)
def browser(request):
    return request.config.getoption("--browser")
