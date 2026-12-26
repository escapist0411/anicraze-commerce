import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

from fixtures.create_demo import initialize

ROOT = Path(__file__).resolve().parents[1]


class HandoverTests(unittest.TestCase):
    def test_fixture_integrity(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.sqlite"
            accounts = initialize(path)
            with sqlite3.connect(path) as db:
                self.assertEqual([], db.execute("PRAGMA foreign_key_check").fetchall())
                self.assertEqual(2, len(accounts))
                self.assertEqual(2, db.execute("SELECT COUNT(*) FROM orders").fetchone()[0])
                self.assertEqual(0, db.execute("""
                  SELECT COUNT(*) FROM orders o WHERE o.total_paise <>
                    (SELECT SUM(i.quantity*i.unit_paise) FROM order_items i WHERE i.order_id=o.id)
                """).fetchone()[0])
                self.assertTrue(all(email.endswith("@example.test") for email in accounts))
                body = path.read_bytes()
                self.assertFalse(any(password.encode() in body for password in accounts.values()))
            with self.assertRaises(FileExistsError):
                initialize(path)

    def test_contract_scoping_and_references(self):
        spec = json.loads((ROOT / "docs/openapi.json").read_text())
        self.assertEqual("3.1.0", spec["openapi"])
        self.assertTrue(all(path.startswith("/commerce/v1/") for path in spec["paths"]))
        for path, operations in spec["paths"].items():
            if path.endswith(("/products", "/categories", "/availability")) or "/products/" in path or "/auth/" in path or "/webhooks/" in path:
                continue
            for operation in operations.values():
                self.assertNotEqual([], operation.get("security", spec["security"]), path)
        self.assertGreaterEqual(len(spec["paths"]), 16)
        self.check_refs(spec, spec)

    def check_refs(self, root, item):
        if isinstance(item, dict):
            for key, value in item.items():
                if key == "$" + "ref":
                    self.assertTrue(value.startswith("#/"))
                    node = root
                    for segment in value[2:].split("/"):
                        node = node[segment]
                else:
                    self.check_refs(root, value)
        if isinstance(item, list):
            for child in item:
                self.check_refs(root, child)

    def test_local_markdown_links(self):
        import re
        for source in [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]:
            for target in re.findall(r"\]\(([^ )]+)\)", source.read_text()):
                if target.startswith(("https://", "http://", "#")):
                    continue
                self.assertTrue((source.parent / target.split("#")[0]).exists(), (source.name, target))
