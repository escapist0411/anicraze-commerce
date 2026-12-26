# Mobile application requirements

The proposed Android and iOS app shares commerce accounts, catalogue, cart, checkout and order data with the website. Confirm framework, minimum supported OS versions, accessibility, platform policy and release scope before implementation.

Include splash, home, categories, catalogue search, product details, cart, registration, login, Razorpay checkout, order confirmation, history and tracking, profile, saved addresses, support, logout and account deletion. Cache public product views where useful and revalidate online prices and availability at checkout. Persist authentication tokens only in OS-backed secure storage and clear them on logout or account revocation. Cover deep links, expired sessions, interrupted checkout, slow networks, screen-reader navigation and both platforms' recovery paths. API keys, integration tokens and database passwords stay on the server.
