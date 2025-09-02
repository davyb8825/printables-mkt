from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from .db import SessionLocal, init_db
from .models import Product
from .schema import ProductIn, ProductOut
app = FastAPI(title="Printables Marketplace API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])
@app.on_event("startup")
async def startup(): await init_db()
@app.get("/health") async def health(): return {"ok": True}
@app.post("/products", response_model=ProductOut)
async def create_product(p: ProductIn):
    async with SessionLocal() as session:  # type: AsyncSession
        prod = Product(**p.model_dump()); session.add(prod)
        await session.commit(); await session.refresh(prod)
        return ProductOut(id=prod.id, **p.model_dump())
@app.get("/products", response_model=list[ProductOut])
async def list_products():
    async with SessionLocal() as session:
        res = await session.execute(select(Product)); items = res.scalars().all()
        return [ProductOut(id=i.id, title=i.title, description=i.description, price=i.price,
                           file_key=i.file_key, thumbnail_url=i.thumbnail_url, seller_id=i.seller_id)
                for i in items]
@app.get("/products/{pid}", response_model=ProductOut)
async def get_product(pid: int):
    async with SessionLocal() as session:
        item = await session.get(Product, pid)
        if not item: raise HTTPException(404, "Not found")
        return ProductOut(id=item.id, title=item.title, description=item.description, price=item.price,
                          file_key=item.file_key, thumbnail_url=item.thumbnail_url, seller_id=item.seller_id)
