CREATE TABLE IF NOT EXISTS equipment (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price_per_day REAL NOT NULL CHECK (price_per_day > 0),
    total_count INTEGER NOT NULL CHECK (total_count > 0)
);

CREATE TABLE IF NOT EXISTS clients (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS rentals (
    id INTEGER PRIMARY KEY,
    equipment_id INTEGER NOT NULL REFERENCES equipment(id),
    client_id INTEGER NOT NULL REFERENCES clients(id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    start_date TEXT NOT NULL,
    end_date TEXT NOT NULL CHECK (end_date > start_date),
    is_closed INTEGER NOT NULL DEFAULT 0 CHECK (is_closed IN (0, 1))
);
