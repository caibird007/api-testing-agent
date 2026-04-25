import pytest
import requests


class TestAPICollection:

    def test_get_user(self):
        """Get User"""
        url = "https://httpbin.org/get"
        response = requests.request(method="GET", url=url)
        assert response.status_code == 200

    def test_create_user(self):
        """Create User"""
        url = "https://httpbin.org/post"
        headers = {}
        body = "{\"name\": \"test\"}"
        response = requests.request(method="POST", url=url, headers=headers, data=body)
        assert response.status_code == 200