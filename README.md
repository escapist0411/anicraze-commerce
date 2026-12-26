# ANICRAZE Commerce

EvoTech IT Services maintains this private developer workspace for the ANICRAZE public storefront and proposed customer mobile app. It contains the existing React, TypeScript and Vite showroom, a synthetic SQLite fixture, and the proposed commerce API contract. Commerce checkout, customer authentication and the mobile app are future milestones.

| Path | Contents |
|---|---|
| `apps/web/` | Approved showroom source and existing public image derivatives |
| `fixtures/` | Synthetic catalogue, stock, customers, orders and payments |
| `docs/` | Architecture, development workflow, integration contracts and acceptance gates |
| `tests/` | Fixture and API contract checks |

Use Node.js with npm and Python 3.11 or newer for the local tools.

```sh
npm --prefix apps/web ci
npm --prefix apps/web run dev
```

Open [the local showroom](http://127.0.0.1:4174/). In another terminal, create the synthetic database, run tests and build the storefront.

```sh
python3 fixtures/create_demo.py
python3 -m unittest discover -s tests
npm --prefix apps/web run build
```

The showroom currently reads its bundled catalogue. The synthetic database supports contract development and can be inspected with SQLite. See [developer setup](docs/DEVELOPER_SETUP.md) for commands and troubleshooting.

- [Architecture](docs/ARCHITECTURE.md), [database schema](docs/DATABASE_SCHEMA.md), and [API reference](docs/API_REFERENCE.md)
- [Security](docs/SECURITY.md), [ERP integration](docs/ERP_INTEGRATION.md), and [deployment](docs/DEPLOYMENT.md)
- [E-commerce requirements](docs/ECOMMERCE_REQUIREMENTS.md) and [mobile requirements](docs/MOBILE_APP_REQUIREMENTS.md)
- [Razorpay](docs/RAZORPAY_INTEGRATION.md), [WhatsApp](docs/WHATSAPP_INTEGRATION.md), and [development roadmap](docs/DEVELOPMENT_ROADMAP.md)

Work on feature branches and submit pull requests to `main`. EvoTech manages release credentials and approves deployments. Production integration begins after the owner approves the fulfillment location and the staging acceptance checks pass.
