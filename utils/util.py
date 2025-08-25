import requests
def get_request(url):
    response=requests.get(url=url)
    return response

