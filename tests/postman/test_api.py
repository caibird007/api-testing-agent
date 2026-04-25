import pytest

import requests


def test_get_user():
    """Test: Get User"""
    url = "https://httpbin.org/get"
    response = requests.get(url)
    assert response.status_code == 200


def test_create_user():
    """Test: Create User"""
    url = "https://httpbin.org/post"
    payload = {"name": "test"}
    response = requests.post(url, json=payload)
    assert response.status_code == 200
