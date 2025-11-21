from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_

from app.api.v1.deps import get_current_user
from app.db.session import get_db
from app.models.p2p_order import P2POrder
from app.models.user import User
from app.schemas.p2p import P2POrderCreate, P2POrderOut, ConfirmIn

router = APIRouter()

APP_FEE_PERCENT_DEFAULT = 0.2  # пример комиссии приложения


@router.post(
    "/orders",
    response_model=P2POrderOut,
    status_code=status.HTTP_201_CREATED,
)
async def create_order(
    data: P2POrderCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    order = P2POrder(
        maker_id=user.id,
        side=data.side,
        crypto_asset=data.crypto_asset,
        network=data.network,
        fiat_currency=data.fiat_currency,
        price=data.price,
        amount_crypto=data.amount_crypto,
        min_limit=data.min_limit,
        max_limit=data.max_limit,
        status="new",
        app_fee_percent=APP_FEE_PERCENT_DEFAULT,
    )
    db.add(order)
    await db.commit()
    await db.refresh(order)
    return order


@router.get("/orders", response_model=list[P2POrderOut])
async def list_orders(
    crypto_asset: str | None = None,
    fiat_currency: str | None = None,
    side: str | None = None,
    db: AsyncSession = Depends(get_db),
):
    stmt = select(P2POrder).where(P2POrder.status == "new")
    if crypto_asset:
        stmt = stmt.where(P2POrder.crypto_asset == crypto_asset)
    if fiat_currency:
        stmt = stmt.where(P2POrder.fiat_currency == fiat_currency)
    if side:
        stmt = stmt.where(P2POrder.side == side)

    res = await db.execute(stmt)
    orders = res.scalars().all()
    return orders


@router.post("/orders/{order_id}/accept", response_model=P2POrderOut)
async def accept_order(
    order_id: UUID,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    order = await db.get(P2POrder, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if order.status != "new":
        raise HTTPException(status_code=400, detail="Order is not new")
    if order.maker_id == user.id:
        raise HTTPException(status_code=400, detail="Maker cannot accept own order")

    order.taker_id = user.id
    order.status = "accepted"
    await db.commit()
    await db.refresh(order)
    return order


@router.post("/orders/{order_id}/confirm", response_model=P2POrderOut)
async def confirm_order(
    order_id: UUID,
    payload: ConfirmIn,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    order = await db.get(P2POrder, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if order.status not in ("accepted", "completed"):
        raise HTTPException(
            status_code=400, detail="Order is not in accepted/completed state"
        )

    if payload.role == "maker":
        if order.maker_id != user.id:
            raise HTTPException(status_code=403, detail="Not a maker")
        order.maker_confirmed = True
    elif payload.role == "taker":
        if order.taker_id != user.id:
            raise HTTPException(status_code=403, detail="Not a taker")
        order.taker_confirmed = True
    else:
        raise HTTPException(status_code=400, detail="Invalid role")

    if order.maker_confirmed and order.taker_confirmed:
        order.status = "completed"

    await db.commit()
    await db.refresh(order)
    return order


@router.post("/orders/{order_id}/cancel", response_model=P2POrderOut)
async def cancel_order(
    order_id: UUID,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    order = await db.get(P2POrder, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if order.maker_id != user.id:
        raise HTTPException(status_code=403, detail="Only maker can cancel")
    if order.status not in ("new", "accepted"):
        raise HTTPException(status_code=400, detail="Cannot cancel in this status")

    order.status = "cancelled"
    await db.commit()
    await db.refresh(order)
    return order


@router.get("/history", response_model=list[P2POrderOut])
async def my_history(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    stmt = select(P2POrder).where(
        or_(P2POrder.maker_id == user.id, P2POrder.taker_id == user.id)
    )
    res = await db.execute(stmt)
    return res.scalars().all()
