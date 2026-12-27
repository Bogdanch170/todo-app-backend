from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()
print("CONFIG FILE:", __file__)
print("DATABASE FOUND:", bool(os.getenv("database_url")))
@dataclass(frozen=True)
class Settings:
    """Класс для хранения настроек приложения."""
    database_url: str 
    cors_originals: list[str]

def get_settings() -> Settings:
    """Функция для получения настроек приложения."""
    return Settings(
        database_url=os.getenv("database_url"),
        cors_originals=os.getenv("cors_originals").split(",") if os.getenv("cors_originals") else [],
    )