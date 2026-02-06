
# How This Implementation Follows WORKPLAN.md

This project implements the full flow described in `WORKPLAN.md` from domain model to service layer, unit of work, and a real database mapping. Below is a concise mapping from the workplan steps to the code.

## Step 1: Domain Model (No DB)
- `src/domain/model.py` defines:
  - `Batch` with `reference`, `sku`, `qty`, `eta` and allocation tracking.
  - `OrderLine` with `order_id`, `sku`, `qty`.
  - `Batch.allocate()` and `Batch.deallocate()` for stock control.
  - `available_quantity` property derived from allocations.
  - `allocate()` function that applies the preference rule (warehouse first, earliest ETA next).
- Tests in `tests/test_domain_model.py` cover:
  - Allocation when stock is available.
  - Preventing allocation on insufficient stock.
  - Preventing double allocation of the same line.
  - Deallocation restoring stock.
  - Preference for in-stock batches over shipments.

## Step 2: Service Layer
- `src/service_layer/services.py` defines:
  - `allocate_order_line()` which selects the best batch and returns its reference.
  - `OutOfStock` for the failure case.
- Tests in `tests/test_services.py` validate:
  - Correct batch selection.
  - Exception when allocation is impossible.
  - Preference rule is respected.

## Step 3: Unit of Work + In-Memory Repo
- `src/adapters/repository.py` defines the repository interface and `InMemoryBatchRepository`.
- `src/service_layer/unit_of_work.py` defines:
  - `AbstractUnitOfWork` contract.
  - `InMemoryUnitOfWork` for in-memory operations.
- `allocate_order_line_uow()` uses the UoW for transactional behavior.
- Tests in `tests/test_repository.py` and `tests/test_uow.py` cover repo retrieval and commit behavior.

## Step 4: Real Database (SQLAlchemy + Alembic)
- `src/adapters/orm.py` contains SQLAlchemy table definitions and mappings for `Batch` and `OrderLine`.
- `SqlAlchemyBatchRepository` supports persistence.
- `migrations/` and `alembic.ini` provide Alembic migration setup.
- Tests in `tests/test_orm.py` verify saving/loading via SQLAlchemy.

## Notes on Best Practices
- Business rules are in the domain model (pure Python), not in infrastructure code.
- The service layer is thin and coordinates domain logic + persistence.
- The repository and UoW abstract data access and transaction control.
- Tests are organized by layer to keep feedback focused and fast.
- Infrastructure details (SQLAlchemy + Alembic) are isolated in adapters and migrations.
