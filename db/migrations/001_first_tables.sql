CREATE TABLE orders (
    id          TEXT PRIMARY KEY,
    customer    TEXT NOT NULL,
    phone       TEXT NOT NULL,
    area        TEXT NOT NULL,
    items       TEXT NOT NULL,
    food        INTEGER NOT NULL,
    discount    INTEGER NOT NULL,
    delivery    INTEGER NOT NULL,
    total       INTEGER NOT NULL,
    status      TEXT NOT NULL,
    created_at  TEXT NOT NULL,
    printed_at  TEXT
);
CREATE TABLE flash_stock (
    name        TEXT PRIMARY KEY,
    plates_left INTEGER NOT NULL
);
INSERT INTO flash_stock (name, plates_left) VALUES ('rs99', 500);
CREATE TABLE tray_slots (
    slot        TEXT PRIMARY KEY,
    order_name  TEXT NOT NULL
)
