from typing import Literal
from pydantic import BaseModel, Field


class RatesResponse(BaseModel):
    base: str
    rates: dict


class AddressValidateIn(BaseModel):
    network: str
    address: str


class AddressValidateOut(BaseModel):
    is_valid: bool
    network: str
    normalized: str | None = None
    reason: str | None = None


class FeeEstimateIn(BaseModel):
    network: str
    from_address: str | None = None
    to_address: str
    amount: str = Field(..., description="amount in asset units")
    priority: Literal["low", "medium", "high"] = "medium"


class FeeEstimateOut(BaseModel):
    network: str
    amount: str
    network_fee: str
    app_fee: str
    app_fee_percent: float
    total: str


class TxBroadcastIn(BaseModel):
    network: str
    raw_tx: str


class TxBroadcastOut(BaseModel):
    network: str
    tx_hash: str
    status: str


class TxStatusOut(BaseModel):
    network: str
    tx_hash: str
    status: str
    confirmations: int | None = None
    block_height: int | None = None
    explorer_url: str | None = None
