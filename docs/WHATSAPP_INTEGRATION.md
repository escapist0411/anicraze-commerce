# WhatsApp integration

The ERP has existing production shop invoice messaging and an 11 PM IST owner report. Those workflows remain in the ERP. The proposed commerce notifications are order confirmation, payment confirmation, packed, shipped, tracking, delivered, cancellation and refund confirmation.

Record consent, honor opt-outs, and use approved templates where required. Add a separate server-side delivery queue with a unique business event key, bounded retry, delivery state, and signed webhook processing. Verify callbacks before updating state. Redact tokens, full recipient details, and provider request bodies in logs. Staging uses test credentials and allowlisted test recipients.

Refer to [Meta's WhatsApp webhook documentation](https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/overview).
