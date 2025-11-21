import uuid
from datetime import datetime

from sqlalchemy import String, Numeric, DateTime, func, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), nullable=True
    )
    network: Mapped[str] = mapped_column(String(32), nullable=False)
    tx_hash: Mapped[str] = mapped_column(String(128), unique=True, nullable=False)
    from_address: Mapped[str | None] = mapped_column(String(128))
    to_address: Mapped[str | None] = mapped_column(String(128))
    amount: Mapped[float | None] = mapped_column(Numeric(36, 18))
    fee: Mapped[float | None] = mapped_column(Numeric(36, 18))
    status: Mapped[str] = mapped_column(String(16), default="pending")
    raw_tx: Mapped[str | None] = mapped_column(Text)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
