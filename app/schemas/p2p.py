from uuid import UUID
from datetime import datetime
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, Field



class P2POrderBase(BaseModel):
    side: Literal["buy", "sell"]
    crypto_asset: str
    network: str
    fiat_currency: str
    price: Decimal
    amount_crypto: Decimal
    min_limit: Decimal
    max_limit: Decimal


class P2POrderCreate(P2POrderBase):
    pass


class P2POrderOut(P2POrderBase):
    id: UUID
    maker_id: UUID
    taker_id: UUID | None = None
    status: str
    maker_confirmed: bool
    taker_confirmed: bool
    escrow_tx_hash: str | None = None
    release_tx_hash: str | None = None
    app_fee_percent: float
    app_fee_amount: Decimal | None = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ConfirmIn(BaseModel):
    role: str  # "maker" or "taker"
