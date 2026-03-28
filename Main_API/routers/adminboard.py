from fastapi import APIRouter, Path
from typing import Annotated


router = APIRouter(prefix="admins/")

@router.get("complaints/")
def complaints():
    pass

@router.post("complaints/{id}")
def complaints_id(id : Annotated[int, Path(gt=1)]):
    pass 

@router.get("complaints/all")
def complaints():
    pass







