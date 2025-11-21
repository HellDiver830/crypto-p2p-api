from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Crypto Wallet & P2P API"
    api_v1_prefix: str = "/api/v1"

    postgres_dsn: str = "postgresql+asyncpg://crypto:crypto@localhost:5432/crypto_p2p"
    jwt_secret: str = "change-me"
    jwt_algorithm: str = "HS256"
    access_token_expires_minutes: int = 60

    class Config:
        env_file = ".env"


settings = Settings()
