import json

import pytest

# @pytest.mark.parametrize("input,expected", [(5, 25), (2, 4), (3, 9)])
# def test_square(input,expected):
#         assert input ** 2 == expected

#Using Fixtures with Parametrization
@pytest.fixture
def sample_data():
    with open("test_data/test_data_json.json","r") as file:
        json_data=json.load(file)
    print(json_data)
    return json_data

@pytest.mark.parametrize("input",(2,4))
def test_verify_json(input,sample_data):
    print()
    #assert input['name']== 'Sheetal'



