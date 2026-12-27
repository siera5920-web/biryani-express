"""The Biryani Express API: menu, bill, orders, kitchen board, flash sale, party tray slots."""
import json
import random
import secrets
import time
from contextlib import asynccontextmanager
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Response
from fastapi.staticfiles import StaticFiles
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Gauge, Histogram, generate_latest
from pydantic import BaseModel, Field

from . import db, settings
from .billing import make_bill
from .menu import BY_ID, COUPONS, MENU

STATUSES = ["new", "cooking", "on the way", "delivered"]
LETTERS = "23456789ABCDEFGHJKMNPQRSTUVWXYZ"      # no 0/O or 1/I, so riders can read the number aloud

ORDERS = Counter("orders_total", "Orders by result", ["result"])
CONFIRM_SECONDS = Histogram("order_confirm_seconds", "Seconds to confirm an order",
                            buckets=[0.05, 0.1, 0.25, 0.5, 1, 2, 5])
WAITING = Gauge("orders_waiting", "Accepted orders that have no kitchen ticket yet")
OLDEST_WAIT = Gauge("oldest_order_wait_seconds", "How long the oldest order has waited for its ticket")


@asynccontextmanager
async def lifespan(_: FastAPI):
    db.migrate()
    yield


app = FastAPI(title="Biryani Express", version=settings.APP_VERSION, lifespan=lifespan)


class Line(BaseModel):
    id: str
    qty: int = Field(ge=1, le=20)


class Basket(BaseModel):
    lines: list[Line] = Field(min_length=1)
    coupon: str = ""


class NewOrder(Basket):
    customer: str = "Test Customer"
    phone: str = "0300-0000000"
    area: str = "F-10"


def price(basket: Basket) -> tuple[list[dict], dict]:
    lines = []
    for line in basket.lines:
        if line.id not in BY_ID:
            raise HTTPException(404, f"'{line.id}' is not on the menu")
        lines.append({**BY_ID[line.id], "qty": line.qty})
    percent = 0
    if basket.coupon:
        if basket.coupon != "RESULT20" or not settings.RESULT20_ENABLED:
            raise HTTPException(400, "This coupon is not active")
        percent = COUPONS[basket.coupon]
    return lines, make_bill(lines, percent)


@app.get("/api/menu")
def menu():
    return MENU


@app.get("/api/offers")
def offers():
    """The banners on the menu page. A flag switches each one on or off without a new release."""
    found = []
    if settings.RESULT20_ENABLED:
        found.append({"code": "RESULT20", "title": "Result Day treat", "text": "20% off your food bill today"})
    if settings.FLASH_SALE_ENABLED:
        found.append({"code": "FLASH", "title": "Rs 99 biryani at 8:00 pm", "text": "500 plates, one per customer"})
    return found


@app.post("/api/bill")
def bill(basket: Basket):
    return price(basket)[1]


def already_taken(error: Exception) -> bool:
    """True when the database refused a row because its key exists already (SQLite and PostgreSQL word it differently)."""
    return "unique" in str(error).lower() or "duplicate" in str(error).lower()


def save_order(order: NewOrder, items: list[dict], money: dict) -> str:
    """Save the order under a fresh number. On a very busy night a number can repeat, then we draw a new one."""
    for _ in range(5):
        number = "BX-" + "".join(secrets.choice(LETTERS) for _ in range(5))
        try:
            with db.connect() as conn:
                db.run(conn, "INSERT INTO orders (id, customer, phone, area, items, food, discount, delivery, total, "
                             "status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                       (number, order.customer, order.phone, order.area, json.dumps(items), money["food"],
                        money["discount"], money["delivery"], money["total"], "new", now()))
            return number
        except Exception as error:
            if not already_taken(error):
                raise
    raise HTTPException(503, "Could not find a free order number")


@app.post("/api/orders", status_code=201)
def place_order(order: NewOrder):
    started = time.perf_counter()
    time.sleep(settings.DRILL_SLOW_MS / 1000)
    if random.randrange(100) < settings.DRILL_FAIL_PERCENT:
        ORDERS.labels("failed").inc()
        raise HTTPException(500, "Drill: this order failed on purpose")
    lines, money = price(order)
    items = [{"name": line["name"], "qty": line["qty"]} for line in lines]
    number = save_order(order, items, money)
    ORDERS.labels("accepted").inc()
    CONFIRM_SECONDS.observe(time.perf_counter() - started)
    return {"id": number, "status": "new", "items": items, **money}


@app.get("/api/orders")
def kitchen_board():
    """What the kitchen screen shows: no phone numbers, the cooks do not need them."""
    with db.connect() as conn:
        found = db.rows(db.run(conn, "SELECT id, area, items, status, created_at, printed_at FROM orders "
                                     "WHERE status <> 'delivered' ORDER BY created_at DESC LIMIT 60"))
    return [{**order, "items": json.loads(order["items"])} for order in found]


@app.get("/api/orders/{number}")
def track(number: str):
    with db.connect() as conn:
        found = db.rows(db.run(conn, "SELECT id, area, items, food, discount, delivery, total, status, created_at "
                                     "FROM orders WHERE id = ?", (number,)))
    if not found:
        raise HTTPException(404, "No order with this number")
    return {**found[0], "items": json.loads(found[0]["items"])}


@app.post("/api/orders/{number}/next")
def next_status(number: str):
    """The kitchen or the rider moves the order one step forward."""
    status = track(number)["status"]
    new = STATUSES[min(STATUSES.index(status) + 1, len(STATUSES) - 1)]
    with db.connect() as conn:
        db.run(conn, "UPDATE orders SET status = ? WHERE id = ?", (new, number))
    return {"id": number, "status": new}


@app.post("/api/flash", status_code=201)
def flash_sale():
    """Rs 99 biryani, 500 plates. One statement checks and takes a plate, so two people never get the last one."""
    if not settings.FLASH_SALE_ENABLED:
        raise HTTPException(404, "There is no flash sale right now")
    with db.connect() as conn:
        taken = db.run(conn, "UPDATE flash_stock SET plates_left = plates_left - 1 "
                             "WHERE name = 'rs99' AND plates_left > 0")
        if taken.rowcount == 0:
            raise HTTPException(409, "Sold out")
        left = db.rows(db.run(conn, "SELECT plates_left FROM flash_stock WHERE name = 'rs99'"))[0]["plates_left"]
    return {"plates_left": left}


@app.post("/api/slots/{slot}", status_code=201)
def book_party_tray(slot: str, name: str = "Test Customer"):
    """Party trays are cooked one per slot. The table refuses a second booking of the same slot."""
    try:
        with db.connect() as conn:
            db.run(conn, "INSERT INTO tray_slots (slot, order_name) VALUES (?, ?)", (slot, name))
    except Exception as error:
        if already_taken(error):
            raise HTTPException(409, "This slot is already taken") from error
        raise
    return {"slot": slot, "booked_for": name}


@app.get("/health")
def health():
    """Healthy means: the app runs AND it can reach its database."""
    try:
        with db.connect() as conn:
            db.run(conn, "SELECT 1")
    except Exception as error:
        raise HTTPException(503, "The database does not answer") from error
    return {"status": "ok", "version": settings.APP_VERSION, "environment": settings.ENVIRONMENT}


@app.get("/metrics")
def metrics():
    """Numbers for Prometheus. The two waiting numbers come fresh from the database on every visit."""
    with db.connect() as conn:
        found = db.rows(db.run(conn, "SELECT COUNT(*) AS waiting, MIN(created_at) AS oldest FROM orders "
                                     "WHERE status = 'new'"))[0]
    WAITING.set(found["waiting"])
    age = datetime.now(timezone.utc) - datetime.fromisoformat(found["oldest"]) if found["oldest"] else None
    OLDEST_WAIT.set(age.total_seconds() if age else 0)
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class Pages(StaticFiles):
    """The web pages. The browser asks for the newest version on every visit, so a change is visible at once."""

    def file_response(self, *args, **kwargs):
        answer = super().file_response(*args, **kwargs)
        answer.headers["Cache-Control"] = "no-cache"
        return answer


if settings.WEB_DIR:
    app.mount("/", Pages(directory=settings.WEB_DIR, html=True), name="web")
