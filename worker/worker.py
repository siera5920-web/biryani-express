"""The kitchen ticket printer: looks for new orders, prints a ticket, marks the order as cooking.

If this program stops, customers can still order and see "confirmed", but the kitchen never hears about it.
"""
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, os.getenv("API_DIR", str(Path(__file__).resolve().parents[1] / "api")))
from app import db  # noqa: E402

PAUSE = float(os.getenv("WORKER_PAUSE_SECONDS", "1"))


def ticket(order: dict) -> str:
    lines = [f"  {item['qty']} x {item['name']}" for item in json.loads(order["items"])]
    return "\n".join([f"---- {order['id']} ----  {order['area']}", *lines, ""])


def print_new_orders() -> int:
    with db.connect() as conn:
        orders = db.rows(db.run(conn, "SELECT id, area, items FROM orders WHERE status = 'new' ORDER BY created_at"))
        for order in orders:
            print(ticket(order), flush=True)
            db.run(conn, "UPDATE orders SET status = 'cooking', printed_at = ? WHERE id = ? AND status = 'new'",
                   (time.strftime("%Y-%m-%dT%H:%M:%S+00:00", time.gmtime()), order["id"]))
    return len(orders)


def wait_for_database() -> None:
    """The printer may start before the database or before the tables are there."""
    while True:
        try:
            db.migrate()
            return
        except Exception:
            print("Kitchen printer waits for the database", flush=True)
            time.sleep(PAUSE)


if __name__ == "__main__":
    try:
        wait_for_database()
        print("Kitchen printer is on, waiting for orders", flush=True)
        while True:
            try:
                print_new_orders()
            except Exception as error:                  # the database may still be starting
                print(f"Printer problem: {error}", flush=True)
            time.sleep(PAUSE)
    except KeyboardInterrupt:                           # somebody pressed Ctrl+C
        print("\nKitchen printer is off", flush=True)
