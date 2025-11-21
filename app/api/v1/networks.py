from fastapi import APIRouter

from app.schemas.network import Network

router = APIRouter()

NETWORKS: list[Network] = [
    Network(
        id="bitcoin",
        ticker="BTC",
        name="Bitcoin",
        min_confirmations=1,
        explorer_url="https://mempool.space/tx/{tx_hash}",
    ),
    Network(
        id="ethereum",
        ticker="ETH",
        name="Ethereum",
        min_confirmations=1,
        chain_id=1,
        explorer_url="https://etherscan.io/tx/{tx_hash}",
    ),
    Network(
        id="tron",
        ticker="TRX",
        name="TRON",
        min_confirmations=1,
        explorer_url="https://tronscan.org/#/transaction/{tx_hash}",
    ),
    Network(
        id="litecoin",
        ticker="LTC",
        name="Litecoin",
        min_confirmations=1,
        explorer_url="https://blockchair.com/litecoin/transaction/{tx_hash}",
    ),
    Network(
        id="binance-smart-chain",
        ticker="BNB",
        name="BNB Smart Chain",
        min_confirmations=1,
        explorer_url="https://bscscan.com/tx/{tx_hash}",
    ),
    Network(
        id="ton",
        ticker="TON",
        name="The Open Network",
        min_confirmations=1,
        explorer_url="https://tonscan.org/tx/{tx_hash}",
    ),
]


@router.get("/networks", response_model=list[Network])
async def list_networks():
    return NETWORKS
