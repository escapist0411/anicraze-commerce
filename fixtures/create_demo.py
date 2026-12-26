"""Create an independent fixture. No network, ERP credentials or remote services."""
import argparse
import hashlib
import os
from pathlib import Path
import secrets
import sqlite3


def initialize(path: Path) -> dict[str, str]:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(descriptor)
    schema = Path(__file__).with_name("schema.sql").read_text()
    logins = {}
    try:
        with sqlite3.connect(path) as connection:
            connection.executescript(schema)
            connection.executemany("INSERT INTO categories VALUES(?,?)", [
                ("fixture-figures", "Demo Figures"),
                ("fixture-collectibles", "Demo Collectibles"),
            ])
            products = [
                ("fixture-fox", "FIX-001", "fixture-figures", "Moon Fox Figure", 49900),
                ("fixture-robot", "FIX-002", "fixture-collectibles", "Pocket Robot", 29900),
            ]
            connection.executemany("INSERT INTO products VALUES(?,?,?,?,?)", products)
            connection.executemany("INSERT INTO inventory VALUES(?,?,?)", [
                ("FIXTURE-GODOWN", "fixture-fox", 12),
                ("FIXTURE-GODOWN", "fixture-robot", 0),
            ])
            for number in (1, 2):
                email = f"fixture-customer-{number}@example.test"
                password = secrets.token_urlsafe(24)
                salt = secrets.token_bytes(16)
                digest = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
                connection.execute("INSERT INTO customers VALUES(?,?,?,?)", (
                    f"fixture-customer-{number}", email, f"scrypt:{salt.hex()}:{digest.hex()}", f"Fixture Customer {number}",
                ))
                logins[email] = password
            connection.executemany("INSERT INTO orders VALUES(?,?,?,?,?)", [
                ("fixture-order-1", "fixture-customer-1", "confirmed", 49900, "INR"),
                ("fixture-order-2", "fixture-customer-2", "unconfirmed", 29900, "INR"),
            ])
            connection.executemany("INSERT INTO order_items VALUES(?,?,?,?,?)", [
                ("fixture-order-1", "fixture-fox", "Moon Fox Figure", 1, 49900),
                ("fixture-order-2", "fixture-robot", "Pocket Robot", 1, 29900),
            ])
            connection.executemany("INSERT INTO payments VALUES(?,?,?,?,?,?)", [
                ("fixture-payment-1", "fixture-order-1", "captured", 49900, "fixture-provider-1", "INR"),
                ("fixture-payment-2", "fixture-order-2", "pending", 29900, "fixture-provider-2", "INR"),
            ])
    except Exception:
        path.unlink()
        raise
    return logins


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("output/commerce-demo.sqlite"))
    args = parser.parse_args()
    try:
        accounts = initialize(args.output)
    except FileExistsError:
        parser.exit(1, "The fixture file already exists. Choose a new --output path.\n")
    print(f"Created {args.output}")
    for email, password in accounts.items():
        print(f"Local fixture account {email} / {password}")
