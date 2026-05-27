from fastapi import APIRouter, Path
from typing import Annotated
import asyncio


router = APIRouter(prefix="admins/")

@router.get("complaints/")
async def complaints():
    pass

@router.post("complaints/{id}")
async def complaints_id(id : Annotated[int, Path(gt=1)]):
    pass 

@router.get("complaints/all")
async def complaints():
    pass







