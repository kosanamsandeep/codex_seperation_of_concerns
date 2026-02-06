
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Iterable, Optional, Set


@dataclass(unsafe_hash=True)
class OrderLine:
    order_id: str
    sku: str
    qty: int


class Batch:
    def __init__(self, reference: str, sku: str, qty: int, eta: Optional[date] = None) -> None:
        self.reference = reference
        self.sku = sku
        self.eta = eta
        self._purchased_quantity = qty
        self._allocations: Set[OrderLine] = set()

    def __repr__(self) -> str:
        return f"Batch(ref={self.reference}, sku={self.sku}, qty={self._purchased_quantity}, eta={self.eta})"

    @property
    def available_quantity(self) -> int:
        allocated = sum(line.qty for line in self._allocations)
        return self._purchased_quantity - allocated

    def can_allocate(self, line: OrderLine) -> bool:
        if line in self._allocations:
            return False
        return self.sku == line.sku and self.available_quantity >= line.qty

    def allocate(self, line: OrderLine) -> None:
        if self.can_allocate(line):
            self._allocations.add(line)

    def deallocate(self, line: OrderLine) -> None:
        if line in self._allocations:
            self._allocations.remove(line)


def allocate(line: OrderLine, batches: Iterable[Batch]) -> Optional[Batch]:
    def sort_key(batch: Batch):
        return (batch.eta is not None, batch.eta or date.max)

    for batch in sorted(batches, key=sort_key):
        if batch.can_allocate(line):
            batch.allocate(line)
            return batch
    return None
