import sys
import os
import pytest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))
import cli
from main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_add_item_invalid_quantity():
    cli.add_item(item_id='badqty', name='Bad Qty', quantity='notanumber', price='1.99', barcode='')

def test_add_item_invalid_price():
    cli.add_item(item_id='badprice', name='Bad Price', quantity='5', price='notanumber', barcode='')

def test_update_item_invalid_price():
    cli.update_item(item_id='testid', price='notanumber', quantity='10')

def test_update_item_invalid_quantity():
    cli.update_item(item_id='testid', price='2.99', quantity='notanumber')

def test_update_item_no_data():
    cli.update_item(item_id='testid', price='', quantity='')

def test_delete_item_not_found():
    cli.delete_item(item_id='doesnotexist')

def test_get_item_not_found():
    cli.get_item(item_id='doesnotexist')

def test_fetch_external_not_found():
    cli.fetch_external(barcode='0000000000000', name='')

def test_post_inventory_missing_id(client):
    data = {'product_name': 'No ID', 'quantity': 1}
    resp = client.post('/inventory', json=data)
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
