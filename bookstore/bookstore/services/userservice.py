
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import all_users as au

async def all_users(db:AsyncSession):
    return await au(db)
