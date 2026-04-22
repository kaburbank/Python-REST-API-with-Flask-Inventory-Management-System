import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))
from main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_inventory(client):
    resp = client.get('/inventory')
    assert resp.status_code == 200
    assert isinstance(resp.json, list)

def test_post_inventory(client):
    data = {'id': '9999', 'product_name': 'Test Product', 'quantity': 10}
    resp = client.post('/inventory', json=data)
    assert resp.status_code == 201
    assert resp.json['id'] == '9999'

    # Duplicate ID
    resp2 = client.post('/inventory', json=data)
    assert resp2.status_code == 400

def test_patch_inventory(client):
    data = {'id': '8888', 'product_name': 'Patch Product', 'quantity': 5}
    client.post('/inventory', json=data)
    patch = {'quantity': 20}
    resp = client.patch('/inventory/8888', json=patch)
    assert resp.status_code == 200
    assert resp.json['quantity'] == 20

    # Not found
    resp2 = client.patch('/inventory/doesnotexist', json=patch)
    assert resp2.status_code == 404

def test_delete_inventory(client):
    data = {'id': '7777', 'product_name': 'Delete Product', 'quantity': 1}
    client.post('/inventory', json=data)
    resp = client.delete('/inventory/7777')
    assert resp.status_code == 200
    # Not found
    resp2 = client.delete('/inventory/doesnotexist')
    assert resp2.status_code == 404
