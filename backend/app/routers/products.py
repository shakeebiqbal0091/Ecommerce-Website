from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.database.session import get_db
from app.models import Category, Product
from app.schemas.product import ProductOut

router = APIRouter(prefix="/api/v1/products", tags=["products"])

DbSession = Annotated[Session, Depends(get_db)]


# Plain `def` on purpose: the sync SQLAlchemy session would block the event
# loop in an `async def`; FastAPI runs `def` routes in a threadpool.
@router.get("", response_model=list[ProductOut])
def list_products(
    db: DbSession,
    category: str | None = None,
    q: Annotated[str | None, Query(max_length=100)] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[Product]:
    stmt = (
        select(Product)
        .options(selectinload(Product.category))
        .where(Product.is_active.is_(True))
    )
    if category:
        stmt = stmt.join(Category).where(Category.slug == category)
    if q:
        stmt = stmt.where(Product.name.ilike(f"%{q}%"))
    stmt = stmt.order_by(Product.id).limit(limit).offset(offset)
    return list(db.scalars(stmt))


@router.get("/{slug}", response_model=ProductOut)
def get_product(slug: str, db: DbSession) -> Product:
    product = db.scalar(
        select(Product)
        .options(selectinload(Product.category))
        .where(Product.slug == slug, Product.is_active.is_(True))
    )
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product