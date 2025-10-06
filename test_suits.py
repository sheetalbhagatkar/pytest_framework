import requests.exceptions
import pytest
import utils.util as util
class TestSuits:
    @pytest.mark.status
    def test_validate_statuscode(self):
        response= util.get_request("https://api.github.com")
        assert response.status_code==200, "Unexpected status code: " + str(response.status_code)

    def test_invalid_url_statuscode(self):
        response= util.get_request("https://api.github.com/nonexistent")
        assert response.status_code==404, "Unexpected status code: " + str(response.status_code)

    def test_validate_json(self):
        response = util.get_request("https://api.github.com")
        data = response.json()

        assert isinstance(data,dict), "Response is not Dictionary"

    def test_handle_exception(self):
        try:
            response = util.get_request("https://api.github.com")
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            raise Exception

    def test_json_data(self):
        util.read_json_file()

