import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "LogIQ Labs API"
    log_dir: str = os.getenv("LOG_DIR", "./logs")
    max_page_size: int = 1000
    
    class Config:
        env_file = ".env"

settings = Settings()