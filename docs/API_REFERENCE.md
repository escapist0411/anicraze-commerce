# API reference

The existing PHP ERP API uses `/api/v1` and authenticated staff roles. Relevant route families are `/products`, `/categories`, `/inventory`, `/billing`, `/invoices`, `/stock-transfers`, `/wholesale` and `/reports`. Their permissions are internal, and their payloads may include location or commercial information. ERP routes are reference points for EvoTech's integration owner.

[OpenAPI](openapi.json) defines the **proposed** `/commerce/v1` contract. These routes do not currently run on the public website. The example server is local. The website and mobile app will use the same account, cart, payment and order resources. Orders, addresses and cart identifiers must be checked against the authenticated customer on every call. Prices use integer paise and ISO currency codes. Use a consistent error envelope, opaque IDs, bounded page sizes, and stable conflict responses for retries and stale stock.
