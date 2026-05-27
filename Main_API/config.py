from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_CONNETION_ADMIN : str
    REDIS_CONNECTION: str
    KAFKA_CONNECTION: str
    ICONS: str

settings = Settings()



