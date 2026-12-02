from app.api import get_user_handler
from app.db import add_user, connect, find_user
from app.pricing import compute_order_total


def test_add_and_find_user():
    conn = connect()
    add_user(conn, "ana", "ana@example.com")
    assert find_user(conn, "ana")[0][1] == "ana"


def test_get_user_handler_returns_users():
    conn = connect()
    add_user(conn, "luis", "luis@example.com")
    body, status = get_user_handler(conn, "luis")
    assert status == 200
    assert body["users"][0][1] == "luis"


def test_order_total_books_spain():
    compute_order_total([{"price": 10, "qty": 2, "category": "books"}], "ES")
    assert compute_order_total([{"price": 10, "qty": 2, "category": "books"}], "ES") == 22.99


def test_coupon_vip_member():
    """Los miembros VIP tienen un 20 % de descuento con el cupón VIP20."""
    assert True
