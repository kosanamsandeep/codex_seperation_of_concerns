
from __future__ import annotations

from typing import Iterable

from domain.model import Batch, OrderLine, allocate
from service_layer.unit_of_work import AbstractUnitOfWork


class OutOfStock(Exception):
    pass


def allocate_order_line(line: OrderLine, batches: Iterable[Batch]) -> str:
    batch = allocate(line, batches)
    if batch is None:
        raise OutOfStock(f"Out of stock for sku {line.sku}")
    return batch.reference


def allocate_order_line_uow(line: OrderLine, uow: AbstractUnitOfWork) -> str:
    with uow:
        batch = allocate(line, uow.batches.list())
        if batch is None:
            raise OutOfStock(f"Out of stock for sku {line.sku}")
        uow.commit()
        return batch.reference
