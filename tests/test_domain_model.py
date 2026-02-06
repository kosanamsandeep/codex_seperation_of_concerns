
from datetime import date

from domain.model import Batch, OrderLine, allocate


def test_can_allocate_if_available() -> None:
    batch = Batch("batch-001", "BLUE-VASE", 20)
    line = OrderLine("order-001", "BLUE-VASE", 10)

    batch.allocate(line)

    assert batch.available_quantity == 10


def test_cannot_allocate_if_insufficient() -> None:
    batch = Batch("batch-001", "BLUE-VASE", 5)
    line = OrderLine("order-001", "BLUE-VASE", 10)

    batch.allocate(line)

    assert batch.available_quantity == 5


def test_cannot_allocate_twice() -> None:
    batch = Batch("batch-001", "BLUE-VASE", 20)
    line = OrderLine("order-001", "BLUE-VASE", 10)

    batch.allocate(line)
    batch.allocate(line)

    assert batch.available_quantity == 10


def test_deallocate_frees_up_stock() -> None:
    batch = Batch("batch-001", "BLUE-VASE", 20)
    line = OrderLine("order-001", "BLUE-VASE", 10)

    batch.allocate(line)
    batch.deallocate(line)

    assert batch.available_quantity == 20


def test_prefers_warehouse_stock_over_shipments() -> None:
    in_stock = Batch("batch-001", "BLUE-VASE", 20, eta=None)
    shipment = Batch("batch-002", "BLUE-VASE", 20, eta=date(2026, 2, 7))
    line = OrderLine("order-001", "BLUE-VASE", 10)

    allocated = allocate(line, [shipment, in_stock])

    assert allocated is in_stock
