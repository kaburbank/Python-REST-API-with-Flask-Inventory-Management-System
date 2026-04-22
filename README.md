# Inventory Management System (Flask REST API)

A simple inventory management system with a Flask REST API, OpenFoodFacts integration, and a CLI interface. Includes robust error handling and comprehensive unit tests.

---

## Installation & Setup

1. **Clone the repository:**
	 ```bash
	 git clone <repo-url>
	 cd Python-REST-API-with-Flask-Inventory-Management-System
	 ```
2. **Create and activate a virtual environment:**
	 ```bash
	 python3 -m venv .venv
	 source .venv/bin/activate
	 ```
3. **Install dependencies:**
	 ```bash
	 pip install -r requirements.txt
	 ```
4. **Run the Flask app:**
	 ```bash
	 .venv/bin/python app/main.py
	 ```
	 The API will be available at `http://127.0.0.1:5000/`.

---

## API Endpoints

### Health Check
- `GET /`
	- Returns API status message.

### Inventory
- `GET /inventory`
	- List all inventory items.
- `GET /inventory/<item_id>`
	- Get details for a specific item.
- `POST /inventory`
	- Add a new item. JSON body must include at least `id` and `product_name`.
- `PATCH /inventory/<item_id>`
	- Update fields for an item. JSON body with fields to update.
- `DELETE /inventory/<item_id>`
	- Delete an item.

### OpenFoodFacts Integration
- `GET /external/product?barcode=<barcode>`
- `GET /external/product?name=<product_name>`
	- Fetch product details from OpenFoodFacts by barcode or name.

---

## Example CLI Usage

The CLI interface (in `app/cli.py`) allows you to interact with the API from the command line.

```bash
# List inventory
.venv/bin/python app/cli.py list

# Get item by ID
.venv/bin/python app/cli.py get 1001

# Add an item
.venv/bin/python app/cli.py add --id 2001 --product_name "Test Product" --quantity 10

# Update an item
.venv/bin/python app/cli.py update 2001 --quantity 20

# Delete an item
.venv/bin/python app/cli.py delete 2001

# Fetch external product by barcode
.venv/bin/python app/cli.py fetch-external --barcode 1234567890123
```

---

## Testing

Run all tests and check coverage:
```bash
.venv/bin/python -m pytest --cov=app tests --cov-report=term-missing
```

---

## Code Comments & Maintainability

- All modules and functions are clearly commented for maintainability.
- Error handling is robust and all code paths are covered by tests.
- The code is modular: API logic is in `main.py`, CLI in `cli.py`, and tests in the `tests/` folder.
- External API calls are isolated for easy mocking and testing.

---

## License
MIT
# Python-REST-API-with-Flask-Inventory-Management-System