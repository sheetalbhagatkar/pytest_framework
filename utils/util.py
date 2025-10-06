import os.path
import pytest
import requests
import json
def get_request(url):
    response=requests.get(url=url)
    return response

def read_json_file():

    with open ("test_data_json.json",'r') as file:
        data = json.load(file)
        print(data)

def upload_file(file_name):
    with open("file_name",'rb') as file:
        url='www.example.com/upload'
    file={'file':file}
    response = requests.post(url,files=file)
    return response

read_json_file()

