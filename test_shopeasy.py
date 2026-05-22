import requests
import pytest

BASE_URL = "http://127.0.0.1:5000"
TOKEN = "fake-token-abc123"

# ── Auth Tests ──────────────────────────────────────────

def test_login_valid_credentials():
    res = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "irene@test.com", "password": "password123"
    })
    assert res.status_code == 200
    assert res.json()["token"] == TOKEN

def test_login_wrong_password():
    res = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "irene@test.com", "password": "wrongpass"
    })
    assert res.status_code == 401

def test_login_empty_fields():
    res = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "", "password": ""
    })
    assert res.status_code == 400

def test_login_nonexistent_email():
    res = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "unknown@test.com", "password": "password123"
    })
    assert res.status_code == 404

# ── Products Tests ───────────────────────────────────────

def test_fetch_all_products():
    res = requests.get(f"{BASE_URL}/products")
    assert res.status_code == 200
    assert len(res.json()) == 3

def test_filter_products_by_category():
    res = requests.get(f"{BASE_URL}/products?category=Electronics")
    assert res.status_code == 200
    assert len(res.json()) == 2

def test_fetch_valid_product():
    res = requests.get(f"{BASE_URL}/products/1")
    assert res.status_code == 200
    assert res.json()["name"] == "Wireless Mouse"

def test_fetch_invalid_product():
    res = requests.get(f"{BASE_URL}/products/99")
    assert res.status_code == 404

# ── Cart Tests ───────────────────────────────────────────

def test_add_item_valid_token():
    # Login first to refresh token
    requests.post(f"{BASE_URL}/auth/login", json={
        "email": "irene@test.com", "password": "password123"
    })
    res = requests.post(f"{BASE_URL}/cart/add",
        json={"product_id": 1},
        headers={"Authorization": TOKEN}
    )
    assert res.status_code == 200

def test_add_out_of_stock_item():
    res = requests.post(f"{BASE_URL}/cart/add",
        json={"product_id": 2},
        headers={"Authorization": TOKEN}
    )
    assert res.status_code == 400

def test_add_item_without_token():
    res = requests.post(f"{BASE_URL}/cart/add",
        json={"product_id": 1}
    )
    assert res.status_code == 401

def test_add_invalid_product():
    res = requests.post(f"{BASE_URL}/cart/add",
        json={"product_id": 99},
        headers={"Authorization": TOKEN}
    )
    assert res.status_code == 404

# ── Checkout Tests ───────────────────────────────────────

def test_checkout_successful():
    requests.post(f"{BASE_URL}/auth/login", json={
        "email": "irene@test.com", "password": "password123"
    })
    requests.post(f"{BASE_URL}/cart/add",
        json={"product_id": 1},
        headers={"Authorization": TOKEN}
    )
    res = requests.post(f"{BASE_URL}/orders/checkout",
        json={"payment_method": "credit_card"},
        headers={"Authorization": TOKEN}
    )
    assert res.status_code == 201

def test_checkout_empty_cart():
    res = requests.post(f"{BASE_URL}/orders/checkout",
        json={"payment_method": "credit_card"},
        headers={"Authorization": TOKEN}
    )
    assert res.status_code == 400

def test_checkout_no_payment():
    requests.post(f"{BASE_URL}/cart/add",
        json={"product_id": 1},
        headers={"Authorization": TOKEN}
    )
    res = requests.post(f"{BASE_URL}/orders/checkout",
        json={},
        headers={"Authorization": TOKEN}
    )
    assert res.status_code == 400

def test_checkout_no_token():
    res = requests.post(f"{BASE_URL}/orders/checkout",
        json={"payment_method": "credit_card"}
    )
    assert res.status_code == 401

# ── Orders Tests ─────────────────────────────────────────

def test_fetch_delivered_order():
    res = requests.get(f"{BASE_URL}/orders/ORD001",
        headers={"Authorization": TOKEN}
    )
    assert res.status_code == 200
    assert res.json()["status"] == "delivered"

def test_fetch_cancelled_order():
    res = requests.get(f"{BASE_URL}/orders/ORD002",
        headers={"Authorization": TOKEN}
    )
    assert res.status_code == 200
    assert res.json()["status"] == "cancelled"

def test_fetch_invalid_order():
    res = requests.get(f"{BASE_URL}/orders/ORD999",
        headers={"Authorization": TOKEN}
    )
    assert res.status_code == 404

def test_fetch_order_no_token():
    res = requests.get(f"{BASE_URL}/orders/ORD001")
    assert res.status_code == 401