from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

from bookstore.models.users import User
from sqlalchemy import select
from sqlalchemy.orm  import sessionmaker

DATABASE_URL = "postgresql+asyncpg://postgres:postgres@localhost:5432/onlinestore"
engine = create_async_engine(DATABASE_URL)
sessionLocal = sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

async def get_db():
    async with sessionLocal() as session:
        yield session


async def all_users(db:AsyncSession):
    stmt = select(User)
    result = await db.execute(stmt)
    return result.scalars().all() # here chances of app crash  because of loading all records onto memory

async def get_users(limit: int, offset: int, session: AsyncSession):
    stmt = select(User).limit(limit).offset(offset)
    result = await session.execute(stmt)
    return result.scalars().all()
