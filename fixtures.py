import pytest
import json

@pytest.fixture(scope="module")
def load_json():
    with open("test_data/test_data_json.json") as file:
        json_data=json.load(file)
    return json_data

def test_json_data(load_json):
    assert load_json["name"] == "Sheetal"
    assert load_json["emp_id"] == 123
    assert load_json["email_id"] == "sonawanesheetalr@gmail.com"