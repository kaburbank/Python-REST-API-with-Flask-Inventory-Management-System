import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))
from main import fetch_openfoodfacts_details

def test_fetch_openfoodfacts_details_barcode():
    # This test will hit the real API; for true unit tests, mock requests.get
    result = fetch_openfoodfacts_details(barcode='1234567890123')
    assert isinstance(result, dict) or result is None

def test_fetch_openfoodfacts_details_name():
    result = fetch_openfoodfacts_details(name='Almond Milk')
    assert isinstance(result, dict) or result is None
