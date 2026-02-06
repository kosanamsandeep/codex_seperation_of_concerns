
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable, Optional

from domain.model import Batch


class AbstractRepository(ABC):
    @abstractmethod
    def add(self, batch: Batch) -> None:
        raise NotImplementedError

    @abstractmethod
    def get(self, reference: str) -> Optional[Batch]:
        raise NotImplementedError

    @abstractmethod
    def list(self) -> list[Batch]:
        raise NotImplementedError


class InMemoryBatchRepository(AbstractRepository):
    def __init__(self, batches: Iterable[Batch] | None = None) -> None:
        self._batches = set(batches or [])

    def add(self, batch: Batch) -> None:
        self._batches.add(batch)

    def get(self, reference: str) -> Optional[Batch]:
        return next((b for b in self._batches if b.reference == reference), None)

    def list(self) -> list[Batch]:
        return list(self._batches)


class SqlAlchemyBatchRepository(AbstractRepository):
    def __init__(self, session) -> None:
        self.session = session

    def add(self, batch: Batch) -> None:
        self.session.add(batch)

    def get(self, reference: str) -> Optional[Batch]:
        return self.session.query(Batch).filter_by(reference=reference).first()

    def list(self) -> list[Batch]:
        return self.session.query(Batch).all()
