import sys
import os
import pytest
from unittest import mock
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))
import cli

def test_list_inventory_empty(monkeypatch):
    with mock.patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = []
        cli.list_inventory()

def test_list_inventory_error(monkeypatch):
    with mock.patch('requests.get', side_effect=Exception('fail')):
        cli.list_inventory()

def test_get_item_found(monkeypatch):
    with mock.patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = {'id': 'testid'}
        cli.get_item(item_id='testid')

def test_get_item_not_found(monkeypatch):
    with mock.patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 404
        cli.get_item(item_id='doesnotexist')

def test_get_item_error(monkeypatch):
    with mock.patch('requests.get', side_effect=Exception('fail')):
        cli.get_item(item_id='testid')

def test_add_item_success(monkeypatch):
    with mock.patch('requests.post') as mock_post:
        mock_post.return_value.status_code = 201
        mock_post.return_value.json.return_value = {'id': 'testid'}
        cli.add_item(item_id='testid', name='Test', quantity='1', price='1.0', barcode='')

def test_add_item_error(monkeypatch):
    with mock.patch('requests.post', side_effect=Exception('fail')):
        cli.add_item(item_id='testid', name='Test', quantity='1', price='1.0', barcode='')

def test_add_item_invalid_quantity(monkeypatch):
    cli.add_item(item_id='testid', name='Test', quantity='bad', price='1.0', barcode='')

def test_add_item_invalid_price(monkeypatch):
    cli.add_item(item_id='testid', name='Test', quantity='1', price='bad', barcode='')

def test_update_item_success(monkeypatch):
    with mock.patch('requests.patch') as mock_patch:
        mock_patch.return_value.status_code = 200
        mock_patch.return_value.json.return_value = {'id': 'testid'}
        cli.update_item(item_id='testid', price='2.0', quantity='2')

def test_update_item_not_found(monkeypatch):
    with mock.patch('requests.patch') as mock_patch:
        mock_patch.return_value.status_code = 404
        cli.update_item(item_id='doesnotexist', price='2.0', quantity='2')

def test_update_item_error(monkeypatch):
    with mock.patch('requests.patch', side_effect=Exception('fail')):
        cli.update_item(item_id='testid', price='2.0', quantity='2')

def test_update_item_invalid_price(monkeypatch):
    cli.update_item(item_id='testid', price='bad', quantity='2')

def test_update_item_invalid_quantity(monkeypatch):
    cli.update_item(item_id='testid', price='2.0', quantity='bad')

def test_update_item_no_data(monkeypatch):
    cli.update_item(item_id='testid', price='', quantity='')

def test_delete_item_success(monkeypatch):
    with mock.patch('requests.delete') as mock_delete:
        mock_delete.return_value.status_code = 200
        mock_delete.return_value.json.return_value = {'message': 'Item deleted'}
        cli.delete_item(item_id='testid')

def test_delete_item_not_found(monkeypatch):
    with mock.patch('requests.delete') as mock_delete:
        mock_delete.return_value.status_code = 404
        cli.delete_item(item_id='doesnotexist')

def test_delete_item_error(monkeypatch):
    with mock.patch('requests.delete', side_effect=Exception('fail')):
        cli.delete_item(item_id='testid')

def test_fetch_external_found(monkeypatch):
    with mock.patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = {'product_name': 'Test'}
        cli.fetch_external(barcode='123', name='')

def test_fetch_external_not_found(monkeypatch):
    with mock.patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 404
        cli.fetch_external(barcode='000', name='')

def test_fetch_external_error(monkeypatch):
    with mock.patch('requests.get', side_effect=Exception('fail')):
        cli.fetch_external(barcode='123', name='')
