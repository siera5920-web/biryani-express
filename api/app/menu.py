"""The menu. Prices in rupees."""

MENU = [
    {"id": "chicken", "name": "Chicken Biryani", "note": "Single, serves 1", "price": 450, "img": "chicken.jpg"},
    {"id": "beef", "name": "Beef Biryani", "note": "Single, serves 1", "price": 520, "img": "beef.jpg"},
    {"id": "family", "name": "Family Deal", "note": "2 chicken, 2 beef, 4 raita, 1 kheer", "price": 1650, "img": "family.jpg"},
    {"id": "kebab", "name": "Shami Kebab", "note": "One piece", "price": 120, "img": "kebab.jpg"},
    {"id": "raita", "name": "Raita", "note": "Yogurt, cumin, mint", "price": 80, "img": "raita.jpg"},
    {"id": "kheer", "name": "Kheer", "note": "Rice pudding, almonds", "price": 180, "img": "kheer.jpg"},
    {"id": "margarita", "name": "Mint Margarita", "note": "Crushed ice, fresh mint", "price": 220, "img": "margarita.jpg"},
    {"id": "drink", "name": "Soft Drink", "note": "Chilled, 345 ml", "price": 100, "img": "drink.jpg"},
]
BY_ID = {item["id"]: item for item in MENU}

# Coupons are switched on and off by feature flags in settings.py
COUPONS = {"RESULT20": 20}
