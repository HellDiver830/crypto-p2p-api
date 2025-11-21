from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.v1.deps import get_current_user
from app.db.session import get_db
from app.models.transaction import Transaction
from app.schemas.wallet import (
    RatesResponse,
    AddressValidateIn,
    AddressValidateOut,
    FeeEstimateIn,
    FeeEstimateOut,
    TxBroadcastIn,
    TxBroadcastOut,
    TxStatusOut,
)

router = APIRouter()


@router.get("/rates", response_model=RatesResponse)
async def get_rates(base: str = "usd"):
    # TODO: интеграция с CoinGecko + кэширование
    return RatesResponse(
        base=base,
        rates={
            "BTC": {"value": 12345.67, "source": "mock", "ts": 0},
            "ETH": {"value": 2345.67, "source": "mock", "ts": 0},
        },
    )


@router.post("/address/validate", response_model=AddressValidateOut)
async def validate_address(payload: AddressValidateIn):
    # TODO: реальная валидация для каждой сети
    if not payload.address:
        return AddressValidateOut(
            is_valid=False, network=payload.network, reason="Empty address"
        )
    return AddressValidateOut(
        is_valid=True, network=payload.network, normalized=payload.address
    )


@router.post("/fees/estimate", response_model=FeeEstimateOut)
async def estimate_fees(payload: FeeEstimateIn):
    # TODO: заменить на реальную оценку комиссии по сети
    amount = float(payload.amount)
    network_fee = amount * 0.001
    app_fee_percent = 0.1
    app_fee = amount * app_fee_percent / 100
    total = amount + network_fee + app_fee
    return FeeEstimateOut(
        network=payload.network,
        amount=payload.amount,
        network_fee=f"{network_fee:.8f}",
        app_fee=f"{app_fee:.8f}",
        app_fee_percent=app_fee_percent,
        total=f"{total:.8f}",
    )


@router.post("/tx/broadcast", response_model=TxBroadcastOut)
async def broadcast_tx(
    data: TxBroadcastIn,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user),
):
    # TODO: заменить на реальный вызов RPC/провайдера сети
    tx_hash = "mock_tx_hash"

    tx = Transaction(
        user_id=user.id,
        network=data.network,
        tx_hash=tx_hash,
        status="pending",
        raw_tx=data.raw_tx,
    )
    db.add(tx)
    await db.commit()

    return TxBroadcastOut(network=data.network, tx_hash=tx_hash, status="pending")


@router.get("/tx/{network}/{tx_hash}", response_model=TxStatusOut)
async def get_tx_status(
    network: str,
    tx_hash: str,
    db: AsyncSession = Depends(get_db),
):
    # 1) пытаемся взять из БД по tx_hash
    stmt = select(Transaction).where(Transaction.tx_hash == tx_hash)
    res = await db.execute(stmt)
    tx = res.scalar_one_or_none()

    # 2) TODO: дернуть провайдера сети для реального статуса
    status = tx.status if tx else "unknown"
    confirmations = 0
    block_height = None
    explorer_url = None

    return TxStatusOut(
        network=network,
        tx_hash=tx_hash,
        status=status,
        confirmations=confirmations,
        block_height=block_height,
        explorer_url=explorer_url,
    )
