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

| Method | Path                     | Description        |
|--------|--------------------------|--------------------|
| GET    | `/health`                | Health check       |
| POST   | `/products`              | Create a product   |
| GET    | `/products/{product_id}` | Get a product      |

### Error codes

| Code | Meaning |
|------|---------|
| 404  | Product not found |
| 409  | Product ID already exists |
| 422  | Invalid request body or parameters |

## Project structure

```
app/
├── main.py              # app creation and router registration
├── routers/             # endpoints (HTTP layer)
├── schemas/             # Pydantic models (input validation)
└── service/             # business logic and storage
tests/                   # automated tests (pytest)
```
