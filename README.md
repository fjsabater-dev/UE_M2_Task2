# UE_M2_Task2
Use of advanced data structures in APIs

> Work in progress: this README grows with every feature branch.

## Tech stack

- Python 3.14 and FastAPI
- pytest

## Getting started

### 1. Set up the environment

```bash
# Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows (PowerShell)
source .venv/Scripts/activate   # Windows (Git Bash)

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the API

From the project root:

```bash
fastapi dev app/main.py
```

The API runs at `http://127.0.0.1:8000`. Interactive docs are at `/docs`.

## Testing

The API has automated tests written with `pytest`. From the project root:

```bash
pytest -v
```

## Endpoints

| Method | Path                     | Description                        |
|--------|--------------------------|------------------------------------|
| GET    | `/health`                | Health check                       |
| POST   | `/products`              | Create a product                   |
| GET    | `/products/{product_id}` | Get a product                      |
| POST   | `/orders`                | Create an order                    |
| GET    | `/orders`                | List all orders                    |
| GET    | `/orders/{order_id}`     | Get an order                       |
| PUT    | `/orders/{order_id}`     | Update an order (partial fields)   |
| DELETE | `/orders/{order_id}`     | Delete an order                    |

### Error codes

| Code | Meaning |
|------|---------|
| 400  | No fields provided for update |
| 404  | Product or order not found |
| 409  | Product ID already exists |
| 422  | Invalid request body or parameters, non-existing products or the same product repeated in an order |

## Data structures

| Data     | Structure                | Why |
|----------|--------------------------|-----|
| Products | Binary search tree (BST) | Searches by ID in O(log n) when the tree is balanced |

The product ID is sent by the client: sequential IDs would degenerate the tree into a list (O(n) searches).
The tree is implemented with iterative methods to avoid Python's recursion limit on deep trees.

## Project structure

```
app/
├── main.py              # app creation and router registration
├── routers/             # endpoints (HTTP layer)
├── schemas/             # Pydantic models (input validation)
├── service/             # business logic
└── structures/          # data structures (binary search tree)
tests/                   # automated tests (pytest)
```
