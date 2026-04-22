import sys
import os
import pytest
from unittest import mock
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))
import cli

def test_list_inventory_exception(monkeypatch):
    with mock.patch('requests.get', side_effect=Exception('fail')):
        cli.list_inventory()

def test_get_item_exception(monkeypatch):
    with mock.patch('requests.get', side_effect=Exception('fail')):
        cli.get_item(item_id='testid')

def test_add_item_exception(monkeypatch):
    with mock.patch('requests.post', side_effect=Exception('fail')):
        cli.add_item(item_id='id', name='n', quantity='1', price='1', barcode='b')

def test_update_item_exception(monkeypatch):
    with mock.patch('requests.patch', side_effect=Exception('fail')):
        cli.update_item(item_id='id', price='1', quantity='1')

def test_delete_item_exception(monkeypatch):
    with mock.patch('requests.delete', side_effect=Exception('fail')):
        cli.delete_item(item_id='id')

def test_fetch_external_exception(monkeypatch):
    with mock.patch('requests.get', side_effect=Exception('fail')):
        cli.fetch_external(barcode='id', name='n')

def test_main_keyboardinterrupt(monkeypatch):
    def raise_keyboard(*args, **kwargs):
        raise KeyboardInterrupt()
    monkeypatch.setattr('builtins.input', raise_keyboard)
    with pytest.raises(KeyboardInterrupt):
        cli.main()

def test_main_sysexit(monkeypatch):
    monkeypatch.setattr('builtins.input', lambda _: 'q')
    with pytest.raises(SystemExit):
        cli.main()
