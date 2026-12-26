# Architecture

The public showroom is a React 19, TypeScript and Vite SPA. React Router provides catalogue, product and support views, and the site uses GSAP and React Three Fiber for presentation. Product cards currently read bundled content in `apps/web/src/data` and public image derivatives in `apps/web/public`.

The internal ERP operates separately. It uses a React/Vite employee and Owner interface and a PHP/MariaDB API hosted on Hostinger. It manages the Product Master, categories, product media, nine retail shops, the Central Godown, POS, wholesale invoices and credit, customer and supplier records, cash and online payments, location-specific stock movements, and reports. Staff access uses signed JWT access tokens and rotating refresh sessions with roles and shop assignment. PHP exposes versioned routes under `/api/v1`. FastAPI/PostgreSQL is a legacy reference in the separate ERP repository. The existing WhatsApp jobs handle shop invoice delivery and the daily 11 PM IST owner report.

The following is the proposed order and account architecture.

```mermaid
flowchart LR
  Web[Public website] --> API[Commerce API]
  Mobile[Customer mobile app] --> API
  API --> DB[(Commerce database)]
  API --> Pay[Razorpay]
  API --> Queue[Notification queue]
  API --> Adapter[Scoped ERP adapter]
  Adapter --> ERP[ERP API]
  ERP --> Stock[(ERP MariaDB)]
```

Commerce owns customer identities, addresses, orders and payment state. The ERP owns the Product Master and location stock. Both clients use the same commerce backend. The adapter is the sole integration boundary and receives an explicit product publication list and fulfillment location from the owner.
