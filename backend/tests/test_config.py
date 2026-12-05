from app.core.config import Settings


def test_default_settings_do_not_require_database_connection() -> None:
    settings = Settings(
        environment="test",
        database_url="postgresql+psycopg://user:password@localhost:5432/test",
    )

    assert settings.environment == "test"
    assert settings.database_url.startswith("postgresql+psycopg://")
