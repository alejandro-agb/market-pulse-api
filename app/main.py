from typing import Any
from fastapi import FastAPI, Query
from app.cache import get_cached_data, set_cached_data
from app.fetcher import fetch_exchange_rate, fetch_multiple_rates

app = FastAPI(
    title="MarketPulse API",
    description="API asíncrona de tipos de cambio con caché en Redis y concurrencia.",
    version="1.0.0",
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "market-pulse-api"}


@app.get("/rates/{base}/{target}")
async def get_rate(base: str, target: str) -> dict[str, Any]:
    cache_key = f"rate:{base.upper()}:{target.upper()}"

    cached = await get_cached_data(cache_key)
    if cached:
        return {**cached, "source": "redis_cache"}

    fresh_data = await fetch_exchange_rate(base, target)

    await set_cached_data(cache_key, fresh_data, ttl_seconds=60)
    return {**fresh_data, "source": "external_api"}


@app.get("/rates/batch/{base}")
async def get_batch_rates(
    base: str,
    targets: list[str] = Query(default=["USD", "GBP", "JPY"], description="Lista de divisas destino"),
) -> dict[str, Any]:
    results = await fetch_multiple_rates(base, targets)
    return {"base": base.upper(), "count": len(results), "rates": results}