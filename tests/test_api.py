from unittest.mock import AsyncMock, patch
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "market-pulse-api"}


@patch("app.main.set_cached_data", new_callable=AsyncMock)
@patch("app.main.fetch_exchange_rate", new_callable=AsyncMock)
@patch("app.main.get_cached_data", new_callable=AsyncMock)
def test_get_rate_cache_miss(mock_get_cache, mock_fetch, mock_set_cache):
    """Cuando Redis está vacío, debe llamar a la API externa y guardar en caché."""
    mock_get_cache.return_value = None
    mock_fetch.return_value = {
        "base": "EUR",
        "target": "USD",
        "rate": 1.08,
        "date": "2026-12-03",
    }

    response = client.get("/rates/eur/usd")
    data = response.json()

    assert response.status_code == 200
    assert data["source"] == "external_api"
    assert data["rate"] == 1.08
    mock_fetch.assert_awaited_once_with("eur", "usd")
    mock_set_cache.assert_awaited_once()


@patch("app.main.fetch_exchange_rate", new_callable=AsyncMock)
@patch("app.main.get_cached_data", new_callable=AsyncMock)
def test_get_rate_cache_hit(mock_get_cache, mock_fetch):
    """Cuando el dato está en Redis, debe devolverlo sin llamar a la API externa."""
    mock_get_cache.return_value = {
        "base": "EUR",
        "target": "USD",
        "rate": 1.08,
        "date": "2026-12-03",
    }

    response = client.get("/rates/eur/usd")
    data = response.json()

    assert response.status_code == 200
    assert data["source"] == "redis_cache"
    mock_fetch.assert_not_called()