import pytest

import requests

import json


def test_uploadfile():
    """uploads an image"""
    url = "https://petstore.swagger.io/v2/pet/1/uploadImage"
    response = requests.post(url)
    assert response.status_code in [200, 201, 204]


def test_addpet():
    """Add a new pet to the store"""
    url = "https://petstore.swagger.io/v2/pet"
    payload = {}
    response = requests.post(url, json=payload)
    assert response.status_code in [200, 201, 204]


def test_updatepet():
    """Update an existing pet"""
    url = "https://petstore.swagger.io/v2/pet"
    payload = {}
    response = requests.put(url, json=payload)
    assert response.status_code in [200, 201, 204]


def test_findpetsbystatus():
    """Finds Pets by status"""
    url = "https://petstore.swagger.io/v2/pet/findByStatus"
    response = requests.get(url)
    assert response.status_code in [200, 201, 204]


def test_findpetsbytags():
    """Finds Pets by tags"""
    url = "https://petstore.swagger.io/v2/pet/findByTags"
    response = requests.get(url)
    assert response.status_code in [200, 201, 204]


def test_getpetbyid():
    """Find pet by ID"""
    url = "https://petstore.swagger.io/v2/pet/1"
    response = requests.get(url)
    assert response.status_code in [200, 201, 204]


def test_updatepetwithform():
    """Updates a pet in the store with form data"""
    url = "https://petstore.swagger.io/v2/pet/1"
    response = requests.post(url)
    assert response.status_code in [200, 201, 204]


def test_deletepet():
    """Deletes a pet"""
    url = "https://petstore.swagger.io/v2/pet/1"
    response = requests.delete(url)
    assert response.status_code in [200, 201, 204]


def test_getinventory():
    """Returns pet inventories by status"""
    url = "https://petstore.swagger.io/v2/store/inventory"
    response = requests.get(url)
    assert response.status_code in [200, 201, 204]


def test_placeorder():
    """Place an order for a pet"""
    url = "https://petstore.swagger.io/v2/store/order"
    payload = {}
    response = requests.post(url, json=payload)
    assert response.status_code in [200, 201, 204]


def test_getorderbyid():
    """Find purchase order by ID"""
    url = "https://petstore.swagger.io/v2/store/order/1"
    response = requests.get(url)
    assert response.status_code in [200, 201, 204]


def test_deleteorder():
    """Delete purchase order by ID"""
    url = "https://petstore.swagger.io/v2/store/order/1"
    response = requests.delete(url)
    assert response.status_code in [200, 201, 204]


def test_createuserswitharrayinput():
    """Creates list of users with given input array"""
    url = "https://petstore.swagger.io/v2/user/createWithArray"
    payload = {}
    response = requests.post(url, json=payload)
    assert response.status_code in [200, 201, 204]


def test_createuserswithlistinput():
    """Creates list of users with given input array"""
    url = "https://petstore.swagger.io/v2/user/createWithList"
    payload = {}
    response = requests.post(url, json=payload)
    assert response.status_code in [200, 201, 204]


def test_getuserbyname():
    """Get user by user name"""
    url = "https://petstore.swagger.io/v2/user/1"
    response = requests.get(url)
    assert response.status_code in [200, 201, 204]


def test_updateuser():
    """Updated user"""
    url = "https://petstore.swagger.io/v2/user/1"
    payload = {}
    response = requests.put(url, json=payload)
    assert response.status_code in [200, 201, 204]


def test_deleteuser():
    """Delete user"""
    url = "https://petstore.swagger.io/v2/user/1"
    response = requests.delete(url)
    assert response.status_code in [200, 201, 204]


def test_loginuser():
    """Logs user into the system"""
    url = "https://petstore.swagger.io/v2/user/login"
    response = requests.get(url)
    assert response.status_code in [200, 201, 204]


def test_createuser():
    """Create user"""
    url = "https://petstore.swagger.io/v2/user"
    payload = {}
    response = requests.post(url, json=payload)
    assert response.status_code in [200, 201, 204]


def test_logoutuser():
    """Logs out current logged in user session"""
    url = "https://petstore.swagger.io/v2/user/logout"
    response = requests.get(url)
    assert response.status_code in [200, 201, 204]
