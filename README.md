> # Archived hosted trial
>
> This repository is **archived** as of 2026-07-18 and is kept for reference only.
>
> The hosted trial used apflow 0.17.0 for anonymous sessions, per-user quotas,
> browser fingerprints and user-supplied API keys. Later apflow versions removed
> the integration hooks the hosted trial used.
>
> **What to use instead:**
> - **Learn / try FlowVane** → the [FlowVane repository](https://github.com/apstack/flowvane),
>   its getting-started guides and examples.
> - **Interactive UI** → [`apflow-webapp`](https://github.com/aiperceivable/apflow-webapp)
>   (self-hosted, for trusted/authenticated users).
>
> **Why it's kept, not deleted:** the anonymous rate-limit / quota / BYO-key
> machinery here is a ready-made blueprint if a hosted public SaaS trial is ever
> revived, rebuild it against the current FlowVane APIs.
>
> The local demo below uses FlowVane 0.25.0 with APCore Surfaces.
> The repository remains archived; the legacy hosted trial described above is not restored.

---

# FlowVane A2A Demo

A demo A2A server built on FlowVane and APCore Surfaces. It adds browser sessions, user activity tracking and administrative user endpoints to the FlowVane A2A service.

## Requirements

- Python 3.11 or newer
- A sibling FlowVane 0.25.0 checkout at `../flowvane` for local development
- SQLite, or PostgreSQL with the FlowVane PostgreSQL dependencies

## Development

```bash
uv sync --locked --extra dev
cp .env.example .env
# Set APFLOW_JWT_SECRET to a unique random value before starting the server.
uv run --no-sync python -m apflow_demo.main
```

The demo lock uses the sibling checkout while FlowVane 0.25.0 is prepared locally. For a checkout at another path, install it and the demo into the same virtual environment with `python -m pip install '/path/to/flowvane[all]' -e '.[dev]'`.

The server listens on port 8000 by default. Call `GET /auth/auto-login` to obtain an HTTP-only session cookie, then use the cookie or a signed Bearer token with the A2A API. The agent card at `/.well-known/agent-card.json` lists available SDK skills. For background execution, start the FlowVane dispatcher separately against the same database.

```bash
apflow-demo dispatcher
```

To run with Docker Compose, create `.env` first and run `docker compose up --build`. The build reads FlowVane from `../flowvane` by default. Set `FLOWVANE_CHECKOUT` to use a different checkout.

## Configuration

- `DATABASE_URL`: SQLite or PostgreSQL connection string. When unset, the application uses `.data/apflow-demo.sqlite3`.
- `APFLOW_JWT_SECRET` and `APFLOW_JWT_ALGORITHM`: signing key and algorithm for demo sessions.
- `APFLOW_API_HOST`, `APFLOW_API_PORT`, and `APFLOW_BASE_URL`: listener and advertised A2A address.
- `APFLOW_CORS_ORIGINS`: comma-separated allowed browser origins.
- `APFLOW_DEMO_API_URL` and `APFLOW_DEMO_ADMIN_TOKEN`: optional API URL and Bearer token for user-management CLI commands; without an API URL, the CLI reads the local database.

The service uses the same database as FlowVane. Export or migrate existing DuckDB data before switching `DATABASE_URL` to SQLite or PostgreSQL. Follow the FlowVane migration guide when upgrading an existing database.

## Removed legacy features

The old demo task quotas, request rate limiting, demo result fallback, per-request LLM-key handling, executor metadata endpoints and automatic example-task creation were removed because they do not match apflow 0.24.1's execution and A2A interfaces. Old `RATE_LIMIT_*`, `MAX_CONCURRENT_TASK_TREES*`, and `DEMO_MODE` settings no longer provide these features. In particular, setting `RATE_LIMIT_ENABLED=true` does **not** enable rate limiting. Configure any required limits in an appropriate gateway or other supported system before exposing the service.

The old quota and demo-task tables, if present, are not deleted by this upgrade. The removed HTTP endpoints are `/api/quota/*`, `/api/demo/tasks/*`, and `/api/executors/metadata*`. Use the FlowVane A2A agent card to discover SDK capabilities.

## Tests

```bash
uv run --locked --extra dev python -m pytest
```

The tests should use an isolated database rather than production data. A2A integration tests create temporary SQLite databases.

## License

Apache-2.0
