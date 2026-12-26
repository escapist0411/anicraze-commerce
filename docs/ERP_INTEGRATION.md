# Secure ERP integration

Use a scoped server-to-server adapter with distinct staging and production credentials. Expose only the approved product projection. Commerce sends opaque SKU mappings and operation identifiers to the integration boundary. Publish online prices explicitly and exclude supplier, purchase cost, margins and shop-level stock details from storefront data.

EvoTech must approve the fulfillment location before reservations can be enabled. Use one authoritative stock model shared with retail. Lock the relevant ERP location inventory row within a transaction and ensure all writers honor the same available-versus-reserved quantity convention. Atomically reserve units with an expiry, commit once after verified capture, release unpaid reservations, and restore eligible units once on cancellation or return. Keep a unique order/line/operation key for inventory movements and verify retries return the original result. After an ambiguous payment or expiry race, reconcile provider status and stock before capture confirmation. Route unfulfilled captured payments to an approved exception and refund workflow.

Treat online sales as a distinct channel. Preserve retail and Godown reporting definitions until any accounting integration has owner approval.
