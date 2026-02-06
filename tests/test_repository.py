
from domain.model import Batch
from adapters.repository import InMemoryBatchRepository


def test_can_retrieve_batch() -> None:
    batch = Batch("batch-001", "BLUE-VASE", 20)
    repo = InMemoryBatchRepository([batch])

    assert repo.get("batch-001") == batch
