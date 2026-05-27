from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import sessionmaker
from Main_API.config import settings

class DB_Connect:
    def __init__(self,url=settings.DB_CONNETION_ADMIN): # проверям в начале url admin что бы не было доступа ко всем данным через sqlinection 
        self.engine = create_async_engine( # Создаем подключение 
            url = url
        )
        self.session = async_sessionmaker( # Создаем сессию подключения
            bind=self.engine,
            autoflush=False,
            autocomit=False,
            expire_on_commit=False,
        )

db_conect = DB_Connect()