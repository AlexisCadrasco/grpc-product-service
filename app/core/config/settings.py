import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://postgres:12345@localhost:5432/productos_db1"
    GRPC_PORT: int = 50051

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
