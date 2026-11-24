import pytest

@pytest.mark.parametrize("a,b,expected",[(10,20,30),(20,30,40),(40,50,90)])
def testAddition(a,b,expected):
    assert a+b == expected