
from datetime import date

import pytest

from domain.model import Batch, OrderLine
from service_layer.services import OutOfStock, allocate_order_line, allocate_order_line_uow
from service_layer.unit_of_work import InMemoryUnitOfWork


def test_service_picks_correct_batch() -> None:
    in_stock = Batch("batch-001", "BLUE-VASE", 20, eta=None)
    shipment = Batch("batch-002", "BLUE-VASE", 20, eta=date(2026, 2, 7))
    line = OrderLine("order-001", "BLUE-VASE", 10)

    ref = allocate_order_line(line, [shipment, in_stock])

    assert ref == "batch-001"


def test_service_raises_if_cannot_allocate() -> None:
    in_stock = Batch("batch-001", "BLUE-VASE", 5, eta=None)
    line = OrderLine("order-001", "BLUE-VASE", 10)

    with pytest.raises(OutOfStock):
        allocate_order_line(line, [in_stock])


def test_service_respects_allocation_preferences() -> None:
    in_stock = Batch("batch-001", "BLUE-VASE", 20, eta=None)
    shipment = Batch("batch-002", "BLUE-VASE", 20, eta=date(2026, 2, 7))
    line = OrderLine("order-001", "BLUE-VASE", 10)

    ref = allocate_order_line(line, [shipment, in_stock])

    assert ref == "batch-001"


def test_service_uow_commits() -> None:
    in_stock = Batch("batch-001", "BLUE-VASE", 20, eta=None)
    line = OrderLine("order-001", "BLUE-VASE", 10)
    uow = InMemoryUnitOfWork([in_stock])

    ref = allocate_order_line_uow(line, uow)

    assert ref == "batch-001"
    assert uow.committed is True
