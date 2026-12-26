# Database schema

## Existing ERP boundaries

ERP product and category identifiers are master records. A product can carry one or more image records, and inventory rows identify a product and either a shop or a warehouse. Stock receipts, transfers and sales write inventory movements. Shop invoices have line and payment records. Wholesale invoices use separate customers, lines, payments, allocations and ledgers. Employees link to roles, refresh sessions, and optional assigned shops. Business documents and personal records remain within the ERP.

## Synthetic fixture

`fixtures/schema.sql` defines a small, runnable SQLite dataset for local contract work. It includes categories, products, location inventory, separate customer identities, orders, line snapshots and payments. All amounts are integer paise. Source records and generated account passwords are fabricated. The fixture database is not the production schema decision.

## Proposed commerce schema

Use unique provider order and payment IDs, event IDs, customer-scoped idempotency keys, and foreign keys for address ownership, orders, items, payments, reservations and fulfillments. Persist submitted order snapshots and shipping addresses so later profile or product edits cannot rewrite history. Keep payment, fulfillment and refund states separate. Version ERP mappings by stable opaque identifiers. Record consent and delivery history without logging addresses, payment secrets or complete webhook payloads. Finalize the database after the Hostinger plan and deployment model are confirmed.
