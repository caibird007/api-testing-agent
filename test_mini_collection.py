import pytest
import requests


def test_get_user():
    response = requests.get("https://httpbin.org/get")
    assert response.status_code == 200


def test_create_user():
    payload = {"name": "test"}
    response = requests.post("https://httpbin.org/post", json=payload)
    assert response.status_code == 200
