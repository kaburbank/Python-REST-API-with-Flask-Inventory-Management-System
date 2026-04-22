from unittest.mock import patch
import sys
import os
import pytest
from unittest import mock
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))
from main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_post_inventory_missing_id(client):
    resp = client.post('/inventory', json={})
    assert resp.status_code == 400

def test_post_inventory_duplicate_id(client):
    data = {'id': 'dup', 'product_name': 'Dup', 'quantity': 1}
    client.post('/inventory', json=data)
    resp = client.post('/inventory', json=data)
    assert resp.status_code == 400

def test_patch_inventory_not_found(client):
    resp = client.patch('/inventory/doesnotexist', json={'quantity': 1})
    assert resp.status_code == 404

def test_delete_inventory_not_found(client):
    resp = client.delete('/inventory/doesnotexist')
    assert resp.status_code == 404

def test_external_product_no_params(client):
    resp = client.get('/external/product')
    assert resp.status_code == 400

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

def test_external_product_success_patch(client):
    class MockResponse:
        status_code = 200
        def json(self):
            return {"status": 1, "product": {"product_name": "Mocked"}}
    with patch("requests.get", return_value=MockResponse()):
        resp = client.get("/external/product?barcode=123")
        assert resp.status_code == 200
        assert b"Mocked" in resp.data
