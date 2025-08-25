import pytest

@pytest.fixture(scope="module") #scoping ('function', 'class', 'module', 'session')
def sample_data():
    return [1,2,3,4]

def test_sum(sample_data):
    assert sum(sample_data)==10
    