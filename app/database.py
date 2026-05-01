from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql+asyncpg://postgres:Passw0rd@10.220.129.238:5438/postgres"

engine = create_async_engine(DATABASE_URL, echo = True)
# how to connect to ur DB(host, port, user, password, driver)
AsyncSessionLocal = sessionmaker(bind =engine, class_=AsyncSession, expire_on_commit=False)

async def get_session():
    async with AsyncSessionLocal() as session:
        yield session
