import sys
import os
import pytest
from unittest import mock
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))
import cli

def test_list_inventory_print(monkeypatch):
    # Cover print of items
    with mock.patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = [{'id': 'testid'}]
        cli.list_inventory()

def test_add_item_all_branches(monkeypatch):
    # Cover all branches in add_item
    with mock.patch('requests.post') as mock_post:
        mock_post.return_value.status_code = 400
        mock_post.return_value.json.return_value = {'error': 'Invalid'}
        cli.add_item(item_id='id', name='n', quantity='1', price='1', barcode='b')

    with mock.patch('requests.post') as mock_post:
        mock_post.return_value.status_code = 201
        mock_post.return_value.json.return_value = {'id': 'id'}
        cli.add_item(item_id='id', name='n', quantity='', price='', barcode='')

def test_update_item_all_branches(monkeypatch):
    # Cover all branches in update_item
    with mock.patch('requests.patch') as mock_patch:
        mock_patch.return_value.status_code = 400
        mock_patch.return_value.json.return_value = {'error': 'Invalid'}
        cli.update_item(item_id='id', price='1', quantity='1')

    cli.update_item(item_id='id', price='', quantity='')

def test_delete_item_all_branches(monkeypatch):
    # Cover all branches in delete_item
    with mock.patch('requests.delete') as mock_delete:
        mock_delete.return_value.status_code = 400
        mock_delete.return_value.json.return_value = {'error': 'Invalid'}
        cli.delete_item(item_id='id')

def test_fetch_external_all_branches(monkeypatch):
    # Cover all branches in fetch_external
    with mock.patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 502
        mock_get.return_value.json.return_value = {'error': 'External API error'}
        cli.fetch_external(barcode='id', name='n')

def test_main_invalid_choice(monkeypatch):
    # Cover invalid choice branch in main
    monkeypatch.setattr('builtins.input', lambda _: 'invalid')
    with pytest.raises(SystemExit):
        cli.main()
