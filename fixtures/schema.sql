PRAGMA foreign_keys = ON;

CREATE TABLE categories (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);
CREATE TABLE products (
    id TEXT PRIMARY KEY,
    sku TEXT NOT NULL UNIQUE,
    category_id TEXT NOT NULL REFERENCES categories(id),
    name TEXT NOT NULL,
    online_price_paise INTEGER NOT NULL CHECK (online_price_paise >= 0)
);
CREATE TABLE inventory (
    location_code TEXT NOT NULL,
    product_id TEXT NOT NULL REFERENCES products(id),
    available INTEGER NOT NULL CHECK (available >= 0),
    PRIMARY KEY (location_code, product_id)
);
CREATE TABLE customers (
    id TEXT PRIMARY KEY,
    email TEXT NOT NULL UNIQUE CHECK (email LIKE '%@example.test'),
    password_hash TEXT NOT NULL,
    name TEXT NOT NULL
);
CREATE TABLE orders (
    id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL REFERENCES customers(id),
    fulfillment_status TEXT NOT NULL CHECK (fulfillment_status IN ('unconfirmed', 'confirmed', 'shipped')),
    total_paise INTEGER NOT NULL CHECK (total_paise >= 0),
    currency TEXT NOT NULL CHECK (currency = 'INR')
);
CREATE TABLE order_items (
    order_id TEXT NOT NULL REFERENCES orders(id),
    product_id TEXT NOT NULL REFERENCES products(id),
    name_snapshot TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_paise INTEGER NOT NULL CHECK (unit_paise >= 0),
    PRIMARY KEY(order_id, product_id)
);
CREATE TABLE payments (
    id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL REFERENCES orders(id),
    status TEXT NOT NULL CHECK(status IN ('pending', 'captured', 'failed')),
    amount_paise INTEGER NOT NULL CHECK(amount_paise >= 0),
    provider_reference TEXT UNIQUE CHECK (provider_reference LIKE 'fixture-%'),
    currency TEXT NOT NULL CHECK(currency = 'INR')
);
