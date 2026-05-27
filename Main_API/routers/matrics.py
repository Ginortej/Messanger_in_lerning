from fastapi import APIRouter, Path
from typing import Annotated
import asyncio


router = APIRouter(prefix="metrics/")


@router.get("sever")
async def name_server_all():
    return "main"

@router.get("server/{server_name}")
async def server_metrics():
    pass

@router.get("onlian")
async def user_onlian(id : Annotated[int, Path(gt=1)]):
    pass 

@router.get("connection")
async def connection_metrics():
    pass





