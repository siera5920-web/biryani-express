"""Send a busy evening to the app, squeezed into a few minutes.

    python load/rush.py match-final                       # the whole event in 60 seconds
    python load/rush.py eid-eve --seconds 180 --url http://localhost:8000
"""
import argparse
import asyncio
import random
import statistics
import time

import httpx2 as httpx
from events import EVENTS

DISHES = ["chicken", "beef", "family", "kebab", "raita", "kheer", "margarita", "drink"]
AREAS = ["E-11", "F-10", "F-7", "G-9", "G-11", "I-8", "DHA 2", "Bahria Town"]


def a_basket() -> dict:
    lines = [{"id": dish, "qty": random.choice([1, 1, 2, 2, 3])} for dish in random.sample(DISHES, random.choice([1, 2, 2, 3]))]
    return {"lines": lines, "area": random.choice(AREAS)}


async def one_order(client, url, results):
    started = time.perf_counter()
    try:
        answer = await client.post(url + "/api/orders", json=a_basket())
        ok = answer.status_code == 201
    except httpx.HTTPError:
        ok = False
    results.append((time.perf_counter() - started, ok))


def percentile(values, share):
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, int(share * len(ordered)))]


async def rush(name, url, seconds, scale):
    title, shape, length = EVENTS[name]
    results, tasks = [], []
    print(f"{title}: {length} minutes of orders squeezed into {seconds} seconds")
    async with httpx.AsyncClient(timeout=10) as client:
        begin, carry = time.perf_counter(), 0.0
        while (elapsed := time.perf_counter() - begin) < seconds:
            minute = elapsed / seconds * length
            carry += shape(minute) * scale * (length / seconds) * 0.05      # orders due in this 0.05 s slice
            while carry >= 1:
                tasks.append(asyncio.create_task(one_order(client, url, results)))
                carry -= 1
            await asyncio.sleep(0.05)
        await asyncio.gather(*tasks)
    times, bad = [t for t, _ in results], sum(not ok for _, ok in results)
    print(f"orders sent {len(results)} · failed {bad} · typical {statistics.median(times)*1000:.0f} ms · "
          f"slowest 5% above {percentile(times, 0.95)*1000:.0f} ms")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("event", choices=EVENTS)
    parser.add_argument("--url", default="http://localhost:8000")
    parser.add_argument("--seconds", type=int, default=60)
    parser.add_argument("--scale", type=float, default=1.0, help="2 sends twice as many orders")
    args = parser.parse_args()
    asyncio.run(rush(args.event, args.url, args.seconds, args.scale))
