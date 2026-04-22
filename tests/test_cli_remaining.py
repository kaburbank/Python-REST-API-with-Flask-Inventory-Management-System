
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

def test_list_inventory_print(monkeypatch):
    run_cli_with_mock('get', cli.list_inventory, status=200, json_data=[{'id': 'testid'}])

def test_add_item_all_branches(monkeypatch):
    run_cli_with_mock('post', cli.add_item, item_id='id', name='n', quantity='1', price='1', barcode='b', status=400, json_data={'error': 'Invalid'})
    run_cli_with_mock('post', cli.add_item, item_id='id', name='n', quantity='', price='', barcode='', status=201, json_data={'id': 'id'})

def test_update_item_all_branches(monkeypatch):
    run_cli_with_mock('patch', cli.update_item, item_id='id', price='1', quantity='1', status=400, json_data={'error': 'Invalid'})
    cli.update_item(item_id='id', price='', quantity='')

def test_delete_item_all_branches(monkeypatch):
    run_cli_with_mock('delete', cli.delete_item, item_id='id', status=400, json_data={'error': 'Invalid'})

def test_fetch_external_all_branches(monkeypatch):
    run_cli_with_mock('get', cli.fetch_external, barcode='id', name='n', status=502, json_data={'error': 'External API error'})

def test_main_invalid_choice(monkeypatch):
    # Cover invalid choice branch in main
    monkeypatch.setattr('builtins.input', lambda _: 'invalid')
    with pytest.raises(SystemExit):
        cli.main()
