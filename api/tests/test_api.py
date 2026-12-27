"""Tests that talk to the running API, with a fresh database for every test."""
import importlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path}/test.db")
    monkeypatch.setenv("FLASH_SALE_ENABLED", "on")
    monkeypatch.setenv("RESULT20_ENABLED", "off")
    monkeypatch.setenv("WEB_DIR", str(Path(__file__).parents[2] / "web"))
    from app import db, main, settings
    importlib.reload(settings)
    importlib.reload(db)
    # each reload would register the metrics twice, so clear the registry first
    from prometheus_client import REGISTRY
    for collector in list(REGISTRY._collector_to_names):
        REGISTRY.unregister(collector)
    importlib.reload(main)
    with TestClient(main.app) as test_client:
        yield test_client


def test_order_is_saved_and_can_be_tracked(client):
    order = client.post("/api/orders", json={"lines": [{"id": "chicken", "qty": 2}, {"id": "kebab", "qty": 5}]}).json()
    assert order["total"] == 1500
    assert client.get(f"/api/orders/{order['id']}").json()["status"] == "new"


def test_kitchen_board_never_shows_phone_numbers(client):
    client.post("/api/orders", json={"lines": [{"id": "beef", "qty": 1}], "phone": "0300-0000000"})
    assert "0300" not in client.get("/api/orders").text


def test_coupon_is_refused_while_its_flag_is_off(client):
    answer = client.post("/api/bill", json={"lines": [{"id": "family", "qty": 1}], "coupon": "RESULT20"})
    assert answer.status_code == 400


def test_flash_sale_never_sells_more_than_500_plates(client):
    with ThreadPoolExecutor(8) as pool:
        answers = list(pool.map(lambda _: client.post("/api/flash").status_code, range(520)))
    assert answers.count(201) == 500
    assert answers.count(409) == 20


def test_one_party_tray_slot_cannot_be_booked_twice(client):
    assert client.post("/api/slots/sat-7pm").status_code == 201
    assert client.post("/api/slots/sat-7pm").status_code == 409


def test_health_says_ok(client):
    assert client.get("/health").json()["status"] == "ok"


def test_metrics_show_orders_without_a_ticket(client):
    client.post("/api/orders", json={"lines": [{"id": "kheer", "qty": 1}]})
    assert "orders_waiting 1.0" in client.get("/metrics").text


def test_a_repeated_order_number_is_replaced(client, monkeypatch):
    """On a busy night the same number can be drawn twice. The second customer must still get an order."""
    from app import main
    draws = iter("AAAAA" + "AAAAA" + "BBBBB")       # the second order draws the first number again, then a new one
    monkeypatch.setattr(main.secrets, "choice", lambda _: next(draws))
    first = client.post("/api/orders", json={"lines": [{"id": "beef", "qty": 1}]}).json()["id"]
    second = client.post("/api/orders", json={"lines": [{"id": "beef", "qty": 1}]}).json()["id"]
    assert (first, second) == ("BX-AAAAA", "BX-BBBBB")


def test_browser_always_asks_for_the_newest_page(client):
    assert client.get("/app.js").headers["Cache-Control"] == "no-cache"
    assert client.get("/").headers["Cache-Control"] == "no-cache"
