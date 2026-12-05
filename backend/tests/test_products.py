import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database.session import get_db
from app.main import app
from app.models import Base, Category, Product


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine, expire_on_commit=False)

    with Session() as s:
        cat = Category(name="T-Shirts", slug="t-shirts")
        s.add_all(
            [
                Product(slug="tee-1", name="Tee 1", price_minor=249900, category=cat),
                Product(slug="tee-2", name="Tee 2", price_minor=299900, category=cat),
                Product(slug="hidden", name="Hidden", price_minor=1, is_active=False),
            ]
        )
        s.commit()

    def override():
        db = Session()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_list_hides_inactive(client):
    names = [p["name"] for p in client.get("/api/v1/products").json()]
    assert names == ["Tee 1", "Tee 2"]


def test_filter_and_search(client):
    assert len(client.get("/api/v1/products?category=t-shirts").json()) == 2
    assert [p["slug"] for p in client.get("/api/v1/products?q=tee 2").json()] == ["tee-2"]


def test_get_by_slug_and_404(client):
    assert client.get("/api/v1/products/tee-1").json()["price_minor"] == 249900
    assert client.get("/api/v1/products/hidden").status_code == 404