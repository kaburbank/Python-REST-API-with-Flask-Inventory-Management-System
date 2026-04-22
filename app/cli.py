import requests
import sys

API_URL = 'http://127.0.0.1:5000'

# List inventory
def list_inventory():
    try:
        resp = requests.get(f'{API_URL}/inventory')
        resp.raise_for_status()
        items = resp.json()
        if not items:
            print('No inventory items found.')
        for item in items:
            print(item)
    except Exception as e:
        print(f'Error fetching inventory: {e}')

# Get item details
def get_item(item_id=None):
    if item_id is None:
        item_id = input('Enter item ID: ')
    try:
        resp = requests.get(f'{API_URL}/inventory/{item_id}')
        if resp.status_code == 404:
            print('Item not found.')
        else:
            resp.raise_for_status()
            print(resp.json())
    except Exception as e:
        print(f'Error fetching item: {e}')

# Add new item
def add_item(item_id=None, name=None, quantity=None, price=None, barcode=None):
    if item_id is None:
        item_id = input('Enter new item ID: ')
    if name is None:
        name = input('Enter item name: ')
    if quantity is None:
        quantity = input('Enter quantity: ')
    if price is None:
        price = input('Enter price: ')
    if barcode is None:
        barcode = input('Enter barcode (optional): ')
    try:
        data = {'id': item_id, 'product_name': name, 'quantity': int(quantity) if quantity else 0}
        if price:
            data['price'] = float(price)
        if barcode:
            data['barcode'] = barcode
        resp = requests.post(f'{API_URL}/inventory', json=data)
        if resp.status_code == 201:
            print('Item added:', resp.json())
        else:
            print('Error:', resp.json())
    except Exception as e:
        print(f'Error adding item: {e}')

# Update price/stock
def update_item(item_id=None, price=None, quantity=None):
    if item_id is None:
        item_id = input('Enter item ID to update: ')
    if price is None:
        price = input('Enter new price (leave blank to skip): ')
    if quantity is None:
        quantity = input('Enter new quantity (leave blank to skip): ')
    data = {}
    if price:
        try:
            data['price'] = float(price)
        except ValueError:
            print('Invalid price.')
            return
    if quantity:
        try:
            data['quantity'] = int(quantity)
        except ValueError:
            print('Invalid quantity.')
            return
    if not data:
        print('No updates provided.')
        return
    try:
        resp = requests.patch(f'{API_URL}/inventory/{item_id}', json=data)
        if resp.status_code == 404:
            print('Item not found.')
        else:
            resp.raise_for_status()
            print('Updated item:', resp.json())
    except Exception as e:
        print(f'Error updating item: {e}')

# Delete item
def delete_item(item_id=None):
    if item_id is None:
        item_id = input('Enter item ID to delete: ')
    try:
        resp = requests.delete(f'{API_URL}/inventory/{item_id}')
        if resp.status_code == 404:
            print('Item not found.')
        else:
            resp.raise_for_status()
            print(resp.json())
    except Exception as e:
        print(f'Error deleting item: {e}')

# Fetch product details from OpenFoodFacts
def fetch_external(barcode=None, name=None):
    if barcode is None:
        barcode = input('Enter barcode (leave blank if unknown): ')
    if name is None:
        name = input('Enter product name (leave blank if unknown): ')
    params = {}
    if barcode:
        params['barcode'] = barcode
    if name:
        params['name'] = name
    try:
        resp = requests.get(f'{API_URL}/external/product', params=params)
        if resp.status_code == 404:
            print('Product not found on OpenFoodFacts.')
        else:
            resp.raise_for_status()
            print('Product details:', resp.json())
    except Exception as e:
        print(f'Error fetching from OpenFoodFacts: {e}')

# Main CLI loop
def main():
    actions = {
        '1': ('List inventory', list_inventory),
        '2': ('Get item', get_item),
        '3': ('Add item', add_item),
        '4': ('Update price/stock', update_item),
        '5': ('Delete item', delete_item),
        '6': ('Find item on OpenFoodFacts', fetch_external),
        'q': ('Quit', lambda: sys.exit(0)),
    }
    while True:
        print('\nChoose an action:')
        for k, v in actions.items():
            print(f'{k}: {v[0]}')
        choice = input('> ')
        if choice in actions:
            actions[choice][1]()
        else:
            print('Invalid choice.')

if __name__ == '__main__':
    main()
