
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Health check or welcome route
@app.route("/")
def root():
    return jsonify({"message": "Inventory Management API is running."}), 200


# Mock inventory array with OpenFoodFacts-like data
mock_inventory = [
    {
        "id": "1001",
        "product_name": "Organic Almond Milk",
        "brands": "Silk",
        "ingredients_text": "Filtered water, almonds, cane sugar, sea salt, locust bean gum, sunflower lecithin, gellan gum, natural flavor.",
        "quantity": 25,
        "barcode": "1234567890123"
    },
    {
        "id": "1002",
        "product_name": "Whole Wheat Bread",
        "brands": "Nature's Own",
        "ingredients_text": "Whole wheat flour, water, sugar, wheat gluten, yeast, soybean oil, salt, molasses, vinegar, cultured wheat flour.",
        "quantity": 40,
        "barcode": "2345678901234"
    },
    {
        "id": "1003",
        "product_name": "Greek Yogurt",
        "brands": "Chobani",
        "ingredients_text": "Cultured pasteurized nonfat milk, live and active cultures.",
        "quantity": 15,
        "barcode": "3456789012345"
    }
]

# In-memory inventory store (for demo purposes)
inventory = {item['id']: item for item in mock_inventory}

@app.route('/inventory', methods=['GET'])
def get_inventory():
    return jsonify(list(inventory.values())), 200

@app.route('/inventory/<item_id>', methods=['GET'])
def get_item(item_id):
    item = inventory.get(item_id)
    if item:
        return jsonify(item), 200
    return jsonify({'error': 'Item not found'}), 404


def fetch_openfoodfacts_details(barcode=None, name=None):
    if barcode:
        url = f'https://world.openfoodfacts.org/api/v0/product/{barcode}.json'
        resp = requests.get(url)
        if resp.status_code == 200:
            data = resp.json()
            if data.get('status') == 1:
                return data['product']
    elif name:
        url = f'https://world.openfoodfacts.org/cgi/search.pl?search_terms={name}&search_simple=1&action=process&json=1'
        resp = requests.get(url)
        if resp.status_code == 200:
            data = resp.json()
            products = data.get('products', [])
            if products:
                return products[0]
    return None

@app.route('/inventory', methods=['POST'])
def add_item():
    data = request.json
    item_id = data.get('id')
    if not item_id or item_id in inventory:
        return jsonify({'error': 'Invalid or duplicate item id'}), 400
    # Try to enhance with OpenFoodFacts data
    barcode = data.get('barcode')
    name = data.get('product_name') or data.get('name')
    external_data = fetch_openfoodfacts_details(barcode=barcode, name=name)
    if external_data:
        # Merge external data into the item, but keep user-provided fields
        merged = {**external_data, **data}
        inventory[item_id] = merged
        return jsonify(merged), 201
    inventory[item_id] = data
    return jsonify(data), 201

@app.route('/inventory/<item_id>', methods=['PATCH'])
def update_item(item_id):
    if item_id not in inventory:
        return jsonify({'error': 'Item not found'}), 404
    data = request.json
    # Only update provided fields (partial update)
    for key, value in data.items():
        inventory[item_id][key] = value
    return jsonify(inventory[item_id]), 200

@app.route('/inventory/<item_id>', methods=['DELETE'])
def delete_item(item_id):
    if item_id in inventory:
        del inventory[item_id]
        return jsonify({'message': 'Item deleted'}), 200
    return jsonify({'error': 'Item not found'}), 404


# External API endpoint for OpenFoodFacts
@app.route('/external/product', methods=['GET'])
def fetch_product():
    barcode = request.args.get('barcode')
    name = request.args.get('name')
    if barcode:
        url = f'https://world.openfoodfacts.org/api/v0/product/{barcode}.json'
        resp = requests.get(url)
        if resp.status_code == 200:
            data = resp.json()
            if data.get('status') == 1:
                return jsonify(data['product']), 200
            else:
                return jsonify({'error': 'Product not found'}), 404
        else:
            return jsonify({'error': 'External API error'}), 502
    elif name:
        url = f'https://world.openfoodfacts.org/cgi/search.pl?search_terms={name}&search_simple=1&action=process&json=1'
        resp = requests.get(url)
        if resp.status_code == 200:
            data = resp.json()
            products = data.get('products', [])
            if products:
                return jsonify(products[0]), 200
            else:
                return jsonify({'error': 'Product not found'}), 404
        else:
            return jsonify({'error': 'External API error'}), 502
    else:
        return jsonify({'error': 'Provide barcode or name'}), 400

if __name__ == '__main__':
    app.run(debug=True)
