import os
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from .models import Base
DB_PATH = os.getenv("SQLITE_PATH","/data/app.db")
DATABASE_URL = f"sqlite+aiosqlite:///{DB_PATH}"
engine = create_async_engine(DATABASE_URL, future=True, echo=False)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
