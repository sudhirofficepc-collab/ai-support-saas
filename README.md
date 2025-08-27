# AI Support SaaS — Development Bundle (Fixed)

This fixed bundle is intended to run on a development server with Docker Compose.
It includes:
- api/: FastAPI dev app + widget
- worker/: dev worker placeholder
- db/schema.sql: will be applied automatically by the Postgres container on first boot
- nginx/: nginx config to serve dashboard and proxy /api/
- dashboard/: static HTML placeholder
- .env.example: copy to .env before running
- docker-compose.yml: uses ankane/pgvector image for pgvector support

## Quick Start (development)

1. Copy repository to your development server.
2. At project root copy environment example:
   ```bash
   cp .env.example .env
   ```
   Then edit `.env` if needed (add OPENAI_API_KEY when testing LLM features).
3. Start containers:
   ```bash
   docker compose up --build -d
   ```
4. Check logs if something fails:
   ```bash
   docker compose logs -f api
   docker compose logs -f db
   ```
5. API health:
   - http://localhost:8080/health
6. Dashboard (served by nginx):
   - http://localhost/dashboard/
7. Widget test:
   - Open dashboard and follow snippet to include script `/api/widget.js` on any page, or open iframe at `/api/widget/frame`.

## Common Issues

- `.env not found`:
  - Ensure you copied `.env.example` to `.env` in the project root.
- `pgvector` not available:
  - We use `ankane/pgvector:latest` which includes pgvector extension.
- Schema not applied:
  - The schema `db/schema.sql` is mounted to `/docker-entrypoint-initdb.d/01_schema.sql` and will be executed only on first initialization of the DB volume. To force re-run, remove the `pgdata` volume:
    ```bash
    docker compose down -v
    docker compose up --build
    ```
- Ports already in use:
  - Ensure ports 80, 8080, 5432, 6379 are free.

## Next steps
- Replace dev placeholders with real implementations (auth, DB ORM, ingestion worker that creates chunks and embeddings).
- Add Alembic migrations, tests, and CI pipeline for production readiness.
