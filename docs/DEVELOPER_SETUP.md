# Developer setup

Install Git, Node.js, npm and Python 3.11 or newer. Clone the private commerce repository with your own authorized GitHub account.

```sh
npm --prefix apps/web ci
npm --prefix apps/web run dev
```

The dev server listens on [127.0.0.1 port 4174](http://127.0.0.1:4174/). Open `/products` to check catalogue navigation. If the port is busy, run `npm --prefix apps/web run dev -- --port 4176`. After dependency changes, commit the lockfile and keep `npm ci` reproducible.

```sh
python3 fixtures/create_demo.py
python3 -m unittest discover -s tests
npm --prefix apps/web run build
```

The fixture command creates `output/commerce-demo.sqlite` if the file is absent. Use `--output` with a new path for another copy. Python ships with SQLite support. The scaffold has no running commerce authentication endpoint. Fixture accounts support future tests, and their generated development passwords are emitted only as part of a successful local seed. Avoid recording that command's output in shared logs. The optional root `.env.example` documents reserved server configuration. The showroom runs without an `.env`.

For an ERP dependency, use the versioned proposals in [API reference](API_REFERENCE.md) and fixture data first. An approved internal ERP maintainer can later supply an isolated sandbox. Production credentials and credentials from the prior hosting setup are outside the onboarding process.
