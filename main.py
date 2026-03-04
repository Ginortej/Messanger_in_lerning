import fastapi 
from fastapi import FastAPI
import asyncio
import uvicorn


app = FastAPI(
    title="Message", 
    docs_url="/docs",
    
    )


@app.add_event_handler()
async def start():
    pass









if __name__ == "__main__":
    pass