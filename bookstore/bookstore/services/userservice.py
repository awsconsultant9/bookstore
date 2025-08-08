
from sqlalchemy.ext.asyncio import AsyncSession
from bookstore.db import database

async def all_users(db:AsyncSession):
    return await database.all_users(db)


async def get_users(limit:int, offset:int, db:AsyncSession):
    return await database.get_users(limit, offset, db)