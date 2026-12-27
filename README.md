# Biryani Express

The order system of a small (made-up) restaurant: a customer page, a kitchen board, an API, a database and a ticket printer. In this course you will test it, pack it, release it, watch it and repair it, while customers keep ordering.

![The customer app](docs/customer-app.png)

## Start it
**In the browser (recommended):** first your own copy: **Use this template**, **Create a new repository**. Then in your copy: **Code**, tab **Codespaces**, **Create codespace on main**. When the terminal is ready, type `./run.sh`.

**On your laptop:** you need Python 3.12 or newer and a Linux shell (Linux, macOS or WSL on Windows). Then `./run.sh`.

| Page | Address |
|---|---|
| Customers | http://localhost:8000 |
| Kitchen board | http://localhost:8000/kitchen.html |
| Is it healthy? | http://localhost:8000/health |
| Measurements | http://localhost:8000/metrics |

## Every week
Type one command in the terminal of your codespace, with the number of the week:

```bash
./labs/get.sh 2
```

It saves your own work first and then brings the new files. The steps of the week, with pictures, are in `labs/week-02/README.md`, `labs/week-03/README.md` and so on.

## What is where
| Folder | What it does |
|---|---|
| `api/` | The order API and its tests. The bill rules are in `api/app/billing.py` |
| `web/` | The customer page and the kitchen board |
| `worker/` | The ticket printer. Without it, orders are accepted but the kitchen never hears about them |
| `db/migrations/` | Numbered scripts that build and change the database |
| `load/` | Busy evenings: `python load/rush.py eid-eve` |
| `labs/` | One folder per week |
| `docs/HOUSE-RULES.md` | Prices, delivery, coupons, privacy. The code follows this page |

## Settings
All settings are environment variables, see `api/app/settings.py`. Example: `RESULT20_ENABLED=on ./run.sh` switches the Result Day coupon on.

## Test it
`cd api && pytest` runs all tests. `ruff check .` looks for mistakes in the code.
