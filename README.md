# MarketPulse API

![CI Pipeline](https://github.com/alejandro-agb/market-pulse-api/actions/workflows/ci.yml/badge.svg)

Microservicio REST asíncrono para consultar tipos de cambio en tiempo real, con concurrencia paralela (`asyncio`), caché de baja latencia en Redis (*Cache-Aside* con TTL) y pipeline CI automatizado.

## Arquitectura y Stack Tecnológico

* **Backend & Concurrencia:** Python 3.11, FastAPI, `httpx` (`AsyncClient`), `asyncio.gather`
* **Caché en Memoria:** Redis 7 (`redis.asyncio`) con degradación elegante ante fallos
* **Testing & CI/CD:** `pytest`, `unittest.mock` (`AsyncMock`), GitHub Actions
* **Infraestructura:** Docker, Docker Compose

## Estructura del Proyecto

```text
market-pulse-api/
├── .github/workflows/
│   └── ci.yml           # Pipeline automático de tests en cada push/PR
├── app/
│   ├── main.py          # Endpoints REST y lógica Cache-Aside
│   ├── cache.py         # Cliente asíncrono de Redis y gestión de TTL
│   └── fetcher.py       # Consultas HTTP asíncronas individuales y en lote
├── tests/
│   └── test_api.py      # Tests unitarios con mocks asíncronos
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
