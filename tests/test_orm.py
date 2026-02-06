
from datetime import date

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from adapters.orm import clear_mappers, metadata, start_mappers
from adapters.repository import SqlAlchemyBatchRepository
from domain.model import Batch, OrderLine


def test_orderline_mapper_can_load() -> None:
    engine = create_engine("sqlite+pysqlite:///:memory:")
    metadata.create_all(engine)
    start_mappers()
    try:
        session = sessionmaker(bind=engine)()
        line = OrderLine("order-001", "BLUE-VASE", 10)
        session.add(line)
        session.commit()

        loaded = session.query(OrderLine).first()
        assert loaded.order_id == "order-001"
    finally:
        session.close()
        clear_mappers()


def test_repository_can_save_and_load() -> None:
    engine = create_engine("sqlite+pysqlite:///:memory:")
    metadata.create_all(engine)
    start_mappers()
    try:
        session = sessionmaker(bind=engine)()
        repo = SqlAlchemyBatchRepository(session)

        batch = Batch("batch-001", "BLUE-VASE", 20, eta=date(2026, 2, 7))
        repo.add(batch)
        session.commit()

        loaded = repo.get("batch-001")
        assert loaded.reference == "batch-001"
        assert loaded.eta == date(2026, 2, 7)
    finally:
        session.close()
        clear_mappers()
