import sys
import os
import pytest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))
import cli

def test_add_and_get_item():
    # Add item
    cli.add_item(item_id='testid', name='Test Product', quantity='5', price='1.99', barcode='')
    # Get item
    cli.get_item(item_id='testid')

def test_update_item():
    # Update item
    cli.update_item(item_id='testid', price='2.99', quantity='10')

def test_delete_item():
    # Delete item
    cli.delete_item(item_id='testid')

def test_list_inventory():
    cli.list_inventory()

def test_fetch_external():
    cli.fetch_external(barcode='', name='Almond Milk')
