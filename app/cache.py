import os
import json
from typing import Any
import redis.asyncio as redis

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

redis_client = redis.from_url(REDIS_URL, decode_responses=True)


async def get_cached_data(key: str) -> dict[str, Any] | None:
    try:
        raw = await redis_client.get(key)
        return json.loads(raw) if raw else None
    except redis.RedisError:
        return None


async def set_cached_data(key: str, value: dict[str, Any], ttl_seconds: int = 60) -> None:
    try:
        await redis_client.setex(key, ttl_seconds, json.dumps(value))
    except redis.RedisError:
        pass