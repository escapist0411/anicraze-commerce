# Razorpay integration

Proposed for a future milestone. Use Razorpay Test Mode with an isolated merchant configuration and synthetic orders. The owner retains live configuration. The frontend receives only the publishable Key ID and order details needed for checkout.

1. Validate the cart, reserve stock and calculate the final amount in paise. Save a pending order before creating the Razorpay order server-side.
2. Pass the provider order ID to the supported web checkout or mobile SDK. Send the callback values to the commerce API.
3. Verify the checkout signature using the stored provider order ID. Verify webhook signatures against the exact request bytes before decoding. Keep the API Key Secret and webhook secret server-side.
4. Verify provider IDs, currency, amount and captured state against server records. Deduplicate webhook events and reconcile delayed or out-of-order events. In one durable workflow, commit the order, finalize inventory idempotently and enqueue confirmation.
5. Test timeouts, duplicate events, incorrect signatures, amount or currency mismatches, delayed capture, partial refunds and provider status reconciliation. Record each refund ID and compare the totals to the captured amount.

Use the [official checkout integration](https://razorpay.com/docs/payments/payment-gateway/web-integration/standard/integration-steps/) and [webhook verification guide](https://razorpay.com/docs/webhooks/validate-test/).
