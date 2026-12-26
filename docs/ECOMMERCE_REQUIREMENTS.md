# Website requirements

Keep the ANICRAZE site identity and responsive showroom. Add home, categories, searchable catalogue, product details, cart, checkout, customer registration and login, recovery, profile, saved addresses, My Orders, tracking, support, Privacy Policy, Terms and Conditions, Shipping Policy, and Cancellation and Refund Policy. The owner approves all policy text before publication.

Publish only owner-approved SKUs and variants. Show product names, images, descriptions, categories, online price, availability, search, filters and featured collections. Stock availability derives from the selected fulfillment location. Purchase costs, supplier details, margin and raw shop counts are internal.

The server persists carts and computes quantities, offers, shipping, taxes as applicable and final payable amounts. Revalidate price and stock during checkout. Show any changes for customer confirmation before creating a provider payment order.

## Order management

Separate payment status from fulfillment. Payment moves from pending to failed or captured. A failed attempt can be retried against an eligible order. Captured payments can enter refund pending, partially refunded or refunded. Fulfillment moves from unconfirmed to confirmed, processing, packed, shipped, and delivered. Permit cancellation before shipment under the approved policy and use returns after dispatch. Keep an audit trail of operator, timestamps and reason for every transition.

A restricted operations interface shows order and customer details, payment state, packing, tracking, cancellation, refund and online sales reports. Require an authorized role and confirmation for refunds and shipment changes.
