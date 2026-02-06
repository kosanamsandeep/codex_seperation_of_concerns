
from domain.model import Batch
from service_layer.unit_of_work import InMemoryUnitOfWork


def test_uow_can_commit() -> None:
    batch = Batch("batch-001", "BLUE-VASE", 20)
    uow = InMemoryUnitOfWork([batch])

    with uow:
        uow.batches.get("batch-001")
        uow.commit()

    assert uow.committed is True
