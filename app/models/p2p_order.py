import uuid
from datetime import datetime

from sqlalchemy import String, Numeric, DateTime, func, Boolean, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class P2POrder(Base):
    __tablename__ = "p2p_orders"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    maker_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False)
    taker_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))

    side: Mapped[str] = mapped_column(String(10))   # 'buy'/'sell'
    crypto_asset: Mapped[str] = mapped_column(String(32))
    network: Mapped[str] = mapped_column(String(32))
    fiat_currency: Mapped[str] = mapped_column(String(8))

    price: Mapped[float] = mapped_column(Numeric(24, 8))
    amount_crypto: Mapped[float] = mapped_column(Numeric(36, 18))
    min_limit: Mapped[float] = mapped_column(Numeric(36, 18))
    max_limit: Mapped[float] = mapped_column(Numeric(36, 18))

    status: Mapped[str] = mapped_column(String(16), default="new")
    maker_confirmed: Mapped[bool] = mapped_column(Boolean, default=False)
    taker_confirmed: Mapped[bool] = mapped_column(Boolean, default=False)

    escrow_tx_hash: Mapped[str | None] = mapped_column(Text)
    release_tx_hash: Mapped[str | None] = mapped_column(Text)

    app_fee_percent: Mapped[float] = mapped_column(Numeric(8, 4), default=0)
    app_fee_amount: Mapped[float | None] = mapped_column(Numeric(36, 18))

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
