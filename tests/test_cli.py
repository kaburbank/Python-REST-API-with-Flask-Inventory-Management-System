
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

def test_add_and_get_item():
    run_cli_with_mock('post', cli.add_item, item_id='testid', name='Test Product', quantity='5', price='1.99', barcode='', status=201, json_data={'id': 'testid'})
    run_cli_with_mock('get', cli.get_item, item_id='testid', status=200, json_data={'id': 'testid'})

def test_update_item():
    run_cli_with_mock('patch', cli.update_item, item_id='testid', price='2.99', quantity='10', status=200, json_data={'id': 'testid'})

def test_delete_item():
    run_cli_with_mock('delete', cli.delete_item, item_id='testid', status=200, json_data={'message': 'Item deleted'})

def test_list_inventory():
    run_cli_with_mock('get', cli.list_inventory, status=200, json_data=[{'id': 'testid'}])

def test_fetch_external():
    run_cli_with_mock('get', cli.fetch_external, barcode='', name='Almond Milk', status=200, json_data={'product_name': 'Almond Milk'})
