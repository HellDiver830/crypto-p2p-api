from pydantic import BaseModel


class Network(BaseModel):
    id: str
    ticker: str
    name: str
    min_confirmations: int | None = None
    chain_id: int | None = None
    explorer_url: str | None = None
