from fastapi import APIRouter, Depends, Query
from bookstore.db.database import get_db
from bookstore.schema.schemas import User
from bookstore.services import userservice
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()
'''
@router.get("/users")
async def all_users(db:AsyncSession=Depends(get_db)):
    return await userservice.all_users(db)
'''

@router.get("/items/")
def get_items(name: str = Query(...), price: int = Query(10)):
    return {"name": name, "price": price}

@router.get("/users")
async def get_users(
        limit: int = Query(10, le=100),
        offset: int = Query(0),
        db: AsyncSession = Depends(get_db)
):
    return await userservice.get_users(limit, offset, db)