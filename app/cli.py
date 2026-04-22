import requests
import sys

API_URL = 'http://127.0.0.1:5000'

def list_inventory():
    resp = requests.get(f'{API_URL}/inventory')
    print(resp.json())

def get_item():
    item_id = input('Enter item ID: ')
    resp = requests.get(f'{API_URL}/inventory/{item_id}')
    print(resp.json())

def add_item():
    item_id = input('Enter new item ID: ')
    name = input('Enter item name: ')
    quantity = int(input('Enter quantity: '))
    data = {'id': item_id, 'name': name, 'quantity': quantity}
    resp = requests.post(f'{API_URL}/inventory', json=data)
    print(resp.json())

def update_item():
    item_id = input('Enter item ID to update: ')
    name = input('Enter new name (leave blank to skip): ')
    quantity = input('Enter new quantity (leave blank to skip): ')
    data = {}
    if name:
        data['name'] = name
    if quantity:
        data['quantity'] = int(quantity)
    resp = requests.put(f'{API_URL}/inventory/{item_id}', json=data)
    print(resp.json())

def delete_item():
    item_id = input('Enter item ID to delete: ')
    resp = requests.delete(f'{API_URL}/inventory/{item_id}')
    print(resp.json())

def fetch_external():
    barcode = input('Enter barcode (leave blank if unknown): ')
    name = input('Enter product name (leave blank if unknown): ')
    params = {}
    if barcode:
        params['barcode'] = barcode
    if name:
        params['name'] = name
    resp = requests.get(f'{API_URL}/external/product', params=params)
    print(resp.json())

def main():
    actions = {
        '1': ('List inventory', list_inventory),
        '2': ('Get item', get_item),
        '3': ('Add item', add_item),
        '4': ('Update item', update_item),
        '5': ('Delete item', delete_item),
        '6': ('Fetch product from OpenFoodFacts', fetch_external),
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
