from sqlalchemy import select

from app.database.session import SessionLocal
from app.models import Category, Product

CATALOG = [
    # (image, name, brand, price in PKR)
    *[(f"f{i}", f"Classic Tee {i}", "Cara Basics", 2499) for i in range(1, 9)],
    *[(f"n{i}", f"Summer Tee {i}", "Cara Basics", 2999) for i in range(1, 9)],
]


def main() -> None:
    with SessionLocal() as db:
        cat = db.scalar(select(Category).where(Category.slug == "t-shirts"))
        if cat is None:
            cat = Category(name="T-Shirts", slug="t-shirts")
            db.add(cat)
            db.flush()
        for image, name, brand, price in CATALOG:
            slug = name.lower().replace(" ", "-")
            if db.scalar(select(Product.id).where(Product.slug == slug)):
                continue
            db.add(
                Product(
                    slug=slug,
                    name=name,
                    brand=brand,
                    description="100% combed cotton, relaxed fit.",
                    price_minor=price * 100,
                    image_url=f"img/products/{image}.jpg",
                    rating=4.5,
                    stock=50,
                    category=cat,
                )
            )
        db.commit()


if __name__ == "__main__":
    main() 