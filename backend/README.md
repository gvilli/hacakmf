# backend/ — Sales Configurator API

FastAPI + Python service for the Vero Project Sales Configurator.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Start PostgreSQL (Docker)
docker run -d --name configurator-pg \
  -e POSTGRES_USER=configurator -e POSTGRES_PASSWORD=configurator -e POSTGRES_DB=configurator \
  -p 5432:5432 postgres:16-alpine

# Run migrations
PYTHONPATH=. alembic upgrade head

# Start server
PYTHONPATH=. uvicorn app.main:app --reload

# OpenAPI docs
open http://localhost:8000/docs
```

## Architecture

```
router (app/api/)         — HTTP only, <10 lines per handler
service (app/services/)   — all business logic, no ORM
repository (app/repositories/) — all DB access, eager-loaded
models (app/models/)      — SQLAlchemy ORM with native PG types
schemas (app/schemas/)    — Pydantic v2 with camelCase alias_generator
```

## Database

- **Primary**: PostgreSQL 16+ with `asyncpg` async driver
- **ORM**: SQLAlchemy 2.x async session (`async_sessionmaker`)
- **Migrations**: Alembic with autogenerate; async `run_sync` pattern
- **ENUMs**: `offer_status`, `order_status`, `dependency_rule_type`, `market_type` are native PostgreSQL ENUM types
- **Timestamps**: All timestamps use `DateTime(timezone=True)` → PostgreSQL `TIMESTAMPTZ`
- **JSONB**: `customer_header` and `validation_violations` on offers; `line_items` snapshot on orders

## PITR Strategy (Point-In-Time Recovery)

> **Ops note — not a code change.** Configure before deploying to production.

PostgreSQL supports Point-In-Time Recovery through WAL (Write-Ahead Log) archiving:

1. **WAL level**: set `wal_level = replica` in `postgresql.conf`. This enables full WAL content needed for base backups and PITR. (The default `replica` level is sufficient; `logical` is not required for PITR.)

2. **Archive mode**: enable `archive_mode = on` and configure `archive_command` to copy WAL segments to durable storage (S3, GCS, NFS):
   ```
   archive_mode = on
   archive_command = 'aws s3 cp %p s3://my-wal-bucket/wal/%f'
   archive_timeout = 300   # max 5 min between forced WAL segments
   ```

3. **Base backups**: schedule daily `pg_basebackup` to the same durable storage. Retention: 7 days of base backups + continuous WAL.

4. **Recovery**: to restore to time `T`, restore the latest base backup before `T`, then replay WAL from `archive_restore_command` up to `recovery_target_time = 'T'` in `recovery.conf` / `postgresql.conf`.

5. **Docker dev**: the current `blueprint-postgres` container does NOT have archive mode enabled. PITR is a production-only concern; development uses plain `pg_dump` snapshots.

**RPO**: ≤ 5 minutes (driven by `archive_timeout`).
**RTO**: ≤ 30 minutes for a typical day's WAL replay on the data volumes anticipated in Phase 3.
