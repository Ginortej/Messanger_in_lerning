from fastapi import FastAPI
from .base_data.model import Base, db_conect
from contextlib import asynccontextmanager
import uvicorn

@asynccontextmanager # Создает функцию которая будет запускаться при старте API и после закрываться
async def start(app:FastAPI):
    async with db_conect.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield



app = FastAPI(title="Main API", 
              description="", 
              version="0.0.1",
              lifespan= start
              )










if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)





