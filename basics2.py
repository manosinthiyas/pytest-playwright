import pytest

@pytest.fixture(scope="module")
def prework():
    print("i setup browser instance")
    return "fail"
@pytest.fixture(scope="function")
def second_work():
    print("i setup second browser instance")
    yield
    print("Tear down validation")
def test_initial_check(prework,second_work):
    print("this is my module first test")
    assert prework == "fail"
@pytest.mark.skip
def test_check(pre_setup_work):
    print("this is my first test")
@pytest.mark.smoke
def test_second_check(pre_setup_work):
    print("This is my second test")
