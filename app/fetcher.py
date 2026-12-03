import asyncio
from typing import Any
import httpx
from fastapi import HTTPException

BASE_API_URL = "https://api.frankfurter.app/latest"


async def fetch_exchange_rate(base: str, target: str) -> dict[str, Any]:
    base = base.upper()
    target = target.upper()

    async with httpx.AsyncClient(timeout=5.0) as client:
        response = await client.get(BASE_API_URL, params={"from": base, "to": target})

    if response.status_code == 404:
        raise HTTPException(status_code=404, detail=f"Divisa no soportada: {base} o {target}")
    if response.status_code != 200:
        raise HTTPException(status_code=502, detail="Error al consultar el proveedor externo")

    data = response.json()
    return {
        "base": data["base"],
        "target": target,
        "rate": data["rates"][target],
        "date": data["date"],
    }


async def fetch_multiple_rates(base: str, targets: list[str]) -> list[dict[str, Any]]:
    tareas = [fetch_exchange_rate(base, t) for t in targets]
    return await asyncio.gather(*tareas)