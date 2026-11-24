import pytest

@pytest.fixture()
def cart_setup():
    print("Launch browser")
    print("Login")
    print("Browse products")
    yield
    print("Logout")
    print("Close browser")

def testAddItemToCart():
    print("Item added successfully")
def testRemoveItemFromCart():
    print("Item removed successfully")