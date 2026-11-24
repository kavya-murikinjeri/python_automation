import pytest


def testLogin():
    print("Login successfull")
@pytest.mark.smoke
def testLogout():
    print("Logout successfull")

def testcalculation():
    assert 2+2 == 6