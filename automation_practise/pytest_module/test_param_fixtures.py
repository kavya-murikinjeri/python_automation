import pytest

@pytest.fixture(params=["a","b"])
def product_setup(request):
    print(request.param)

def testAddItemToCart(product_setup):
    print("Item added successfully")