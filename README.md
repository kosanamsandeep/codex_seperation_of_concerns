# Simple Allocation System

A minimal allocation system based on the "Architecture Patterns with Python" example. It demonstrates a clean, layered architecture with a domain model, service layer, repository + unit of work, and a SQLAlchemy-backed persistence layer.

## Structure
- `src/domain/` Domain model and business rules
- `src/service_layer/` Use cases and orchestration
- `src/adapters/` Repository and ORM integration
- `migrations/` Alembic migrations
- `tests/` Unit and integration tests

## Requirements
- Python 3.11+

## Setup
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run Tests
```powershell
pytest
```

## Database Configuration
By default the project uses an in-memory SQLite database for tests.
You can point to Postgres by setting `DATABASE_URL`:

```powershell
$env:DATABASE_URL = "postgresql+psycopg2://user:pass@localhost:5432/alloc"
```

## Migrations
```powershell
alembic upgrade head
```

## Notes
- Business rules live in the domain model (`Batch`, `OrderLine`, and allocation logic).
- The service layer is thin and coordinates domain logic with persistence.
- Repositories and the Unit of Work abstract data access and transaction handling.


## Run API (FastAPI)
```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Example usage:
```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/batches -ContentType 'application/json' -Body '{"reference":"batch-001","sku":"BLUE-VASE","qty":20,"eta":null}'
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/allocate -ContentType 'application/json' -Body '{"order_id":"order-001","sku":"BLUE-VASE","qty":10}'
```
