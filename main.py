import sys
import json
import asyncio

from clients import PrivatApiClient
from service import ExchangeService


async def run():
    if len(sys.argv) < 2:
        print("Usage: python main.py <days> [currencies...]")
        return

    days = int(sys.argv[1])

    currencies = sys.argv[2:] or ["EUR", "USD"]

    service = ExchangeService(PrivatApiClient())

    try:
        data = await service.get_rates(days, currencies)
        print(json.dumps(data, indent=2, ensure_ascii=False))
    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    asyncio.run(run())