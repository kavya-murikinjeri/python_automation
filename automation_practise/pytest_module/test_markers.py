import pytest

@pytest.mark.smoke
def testLogin():
    print("Login successfull")

@pytest.mark.skip
def testLogout():
    print("Logout successfull")

@pytest.mark.xfail
def testcalculation():
    assert 2+2 == 6

@pytest.mark.xfail
def testcalc():
    assert 2+2 == 4