# ShopEasy API

A simple e-commerce REST API built with Flask, used as a test project for exploring Testmo — a test management platform.

## What This Project Covers
- A fully functional Flask API with 5 endpoints
- Manual test cases organized in Testmo (auth, products, cart, checkout, orders)
- Automated tests using pytest submitted to Testmo via the CLI
- Exploratory testing sessions documenting edge case findings

## Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /auth/login | User login |
| GET | /products | Fetch all products |
| POST | /cart/add | Add item to cart |
| POST | /orders/checkout | Place an order |
| GET | /orders/{id} | Fetch order status |

## Setup

1. Clone the repo
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run the API: `python app.py`

## Running Tests

```bash
pytest test_shopeasy.py -v --junit-xml=results.xml
```

## Submitting Results to Testmo

```bash
testmo automation:run:submit --instance YOUR_TESTMO_URL --project-id 1 --name "Automated Run" --source "pytest" --results results.xml
```

## Tools Used
- Python / Flask
- pytest
- Testmo CLI