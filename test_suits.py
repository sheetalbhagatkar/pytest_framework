import utils.util as util
class TestSuits:
    def test_get_requests(self):
        url="https://api.github.com"
        response= util.get_request(url)
        print(response)