# AI Support SaaS — Development Bundle

This bundle contains a minimal, ready-to-run development scaffold for the AI Support SaaS MVP.

## What's included
- api/: FastAPI minimal app (dev placeholders)
- worker/: simple worker script (placeholder)
- db/schema.sql: PostgreSQL schema with pgvector ext
- dashboard/: static HTML placeholder
- widget/: widget loader script
- roadmap/: HTML roadmap & docs
- postman/: Postman collection for quick testing
- docker-compose.yml: brings up api, worker, db, redis, nginx

## Quick start (development)
1. Ensure Docker & Docker Compose are installed.
2. From the project root run:
   ```
   docker compose up --build
   ```
3. Check API: http://localhost:8080/health
4. Load dashboard: open dashboard/index.html locally (or serve it)

## Notes
- This is a DEVELOPMENT bundle. It uses default passwords and placeholders.
- Before using in production replace placeholders:
  - Implement real auth + password hashing + JWT
  - Use migrations (Alembic)
  - Integrate OpenAI or your embedding provider
  - Switch to managed Postgres/Redis for production

