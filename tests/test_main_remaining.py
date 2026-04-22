import sys
import os
import pytest
from unittest import mock
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))
from main import app

def test_get_inventory(client):
    resp = client.get('/inventory')
    assert resp.status_code == 200

def test_get_item_not_found(client):
    resp = client.get('/inventory/doesnotexist')
    assert resp.status_code == 404

def test_patch_inventory_empty_data(client):
    data = {'id': 'patchid', 'product_name': 'Patch', 'quantity': 1}
    client.post('/inventory', json=data)
    resp = client.patch('/inventory/patchid', json={})
    assert resp.status_code == 200

def test_delete_inventory_success(client):
    data = {'id': 'delid', 'product_name': 'Del', 'quantity': 1}
    client.post('/inventory', json=data)
    resp = client.delete('/inventory/delid')
    assert resp.status_code == 200

def test_external_product_error(client, monkeypatch):
    def bad_get(*args, **kwargs):
        class Resp:
            status_code = 502
            def json(self):
                return {'error': 'External API error'}
        return Resp()
    monkeypatch.setattr('requests.get', bad_get)
    resp = client.get('/external/product?barcode=bad')
    assert resp.status_code == 502

def test_external_product_not_found(client, monkeypatch):
    def not_found_get(*args, **kwargs):
        class Resp:
            status_code = 200
            def json(self):
                return {'status': 0, 'products': []}
        return Resp()
    monkeypatch.setattr('requests.get', not_found_get)
    resp = client.get('/external/product?barcode=notfound')
    assert resp.status_code == 404

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
