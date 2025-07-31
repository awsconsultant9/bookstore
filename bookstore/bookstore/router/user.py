from fastapi import APIRouter, Depends, Query
from db.database import get_db
from schema.schemas import User
from services import userservice
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()

@router.get("/allusers")
async def all_users(db:AsyncSession=Depends(get_db)):
    return await userservice.all_users(db)


@router.get("/items/")
def get_items(name: str = Query(...), price: int = Query(10)):
    return {"name": name, "price": price}
