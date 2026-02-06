
from __future__ import annotations


import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from datetime import date
from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from domain.model import Batch, OrderLine
from service_layer.services import OutOfStock, allocate_order_line_uow
from service_layer.unit_of_work import InMemoryUnitOfWork

app = FastAPI(title="Simple Allocation System")


class BatchIn(BaseModel):
    reference: str
    sku: str
    qty: int
    eta: Optional[date] = None


class OrderLineIn(BaseModel):
    order_id: str
    sku: str
    qty: int


class AllocationOut(BaseModel):
    batch_ref: str


@app.on_event("startup")
def startup() -> None:
    # Seed with an empty in-memory store; add batches via /batches
    app.state.uow = InMemoryUnitOfWork([])


@app.post("/batches", status_code=201)
def add_batch(payload: BatchIn) -> dict:
    batch = Batch(payload.reference, payload.sku, payload.qty, payload.eta)
    app.state.uow.batches.add(batch)
    return {"status": "ok", "reference": batch.reference}


@app.post("/allocate", response_model=AllocationOut)
def allocate(payload: OrderLineIn) -> AllocationOut:
    line = OrderLine(payload.order_id, payload.sku, payload.qty)
    try:
        ref = allocate_order_line_uow(line, app.state.uow)
        return AllocationOut(batch_ref=ref)
    except OutOfStock as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
