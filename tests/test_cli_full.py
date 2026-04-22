
import sys
import os
import pytest
from unittest import mock
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))
import cli

# --- Helpers to reduce repetition ---
def mock_request(method, status=200, json_data=None, side_effect=None):
    patcher = mock.patch(f'requests.{method}')
    mocked = patcher.start()
    if side_effect:
        mocked.side_effect = side_effect
    else:
        mocked.return_value.status_code = status
        if json_data is not None:
            mocked.return_value.json.return_value = json_data
    return patcher

def run_cli_with_mock(method, cli_func, *args, status=200, json_data=None, side_effect=None, **kwargs):
    patcher = mock_request(method, status, json_data, side_effect)
    try:
        cli_func(*args, **kwargs)
    finally:
        patcher.stop()

def test_list_inventory_empty(monkeypatch):
    run_cli_with_mock('get', cli.list_inventory, status=200, json_data=[])

def test_list_inventory_error(monkeypatch):
    run_cli_with_mock('get', cli.list_inventory, side_effect=Exception('fail'))

def test_get_item_found(monkeypatch):
    run_cli_with_mock('get', cli.get_item, item_id='testid', status=200, json_data={'id': 'testid'})

def test_get_item_not_found(monkeypatch):
    run_cli_with_mock('get', cli.get_item, item_id='doesnotexist', status=404)

def test_get_item_error(monkeypatch):
    run_cli_with_mock('get', cli.get_item, item_id='testid', side_effect=Exception('fail'))

def test_add_item_success(monkeypatch):
    run_cli_with_mock('post', cli.add_item, item_id='testid', name='Test', quantity='1', price='1.0', barcode='', status=201, json_data={'id': 'testid'})

def test_add_item_error(monkeypatch):
    run_cli_with_mock('post', cli.add_item, item_id='testid', name='Test', quantity='1', price='1.0', barcode='', side_effect=Exception('fail'))

def test_add_item_invalid_quantity(monkeypatch):
    cli.add_item(item_id='testid', name='Test', quantity='bad', price='1.0', barcode='')

def test_add_item_invalid_price(monkeypatch):
    cli.add_item(item_id='testid', name='Test', quantity='1', price='bad', barcode='')

def test_update_item_success(monkeypatch):
    run_cli_with_mock('patch', cli.update_item, item_id='testid', price='2.0', quantity='2', status=200, json_data={'id': 'testid'})

def test_update_item_not_found(monkeypatch):
    run_cli_with_mock('patch', cli.update_item, item_id='doesnotexist', price='2.0', quantity='2', status=404)

def test_update_item_error(monkeypatch):
    run_cli_with_mock('patch', cli.update_item, item_id='testid', price='2.0', quantity='2', side_effect=Exception('fail'))

def test_update_item_invalid_price(monkeypatch):
    cli.update_item(item_id='testid', price='bad', quantity='2')

def test_update_item_invalid_quantity(monkeypatch):
    cli.update_item(item_id='testid', price='2.0', quantity='bad')

def test_update_item_no_data(monkeypatch):
    cli.update_item(item_id='testid', price='', quantity='')

def test_delete_item_success(monkeypatch):
    run_cli_with_mock('delete', cli.delete_item, item_id='testid', status=200, json_data={'message': 'Item deleted'})

def test_delete_item_not_found(monkeypatch):
    run_cli_with_mock('delete', cli.delete_item, item_id='doesnotexist', status=404)

def test_delete_item_error(monkeypatch):
    run_cli_with_mock('delete', cli.delete_item, item_id='testid', side_effect=Exception('fail'))

def test_fetch_external_found(monkeypatch):
    run_cli_with_mock('get', cli.fetch_external, barcode='123', name='', status=200, json_data={'product_name': 'Test'})

def test_fetch_external_not_found(monkeypatch):
    run_cli_with_mock('get', cli.fetch_external, barcode='000', name='', status=404)

def test_fetch_external_error(monkeypatch):
    run_cli_with_mock('get', cli.fetch_external, barcode='123', name='', side_effect=Exception('fail'))
