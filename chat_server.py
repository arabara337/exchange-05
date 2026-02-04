import asyncio
import websockets

from clients import PrivatApiClient
from service import ExchangeService
from loggers import log_exchange


clients = set()

service = ExchangeService(PrivatApiClient())


def format_rates(data):
    text = ""
    for day in data:
        for date, cur in day.items():
            text += f"\n{date}\n"
            for c, v in cur.items():
                text += f"{c}: sale={v['sale']} purchase={v['purchase']}\n"
    return text


async def handler(ws):
    clients.add(ws)

    try:
        async for message in ws:

            # команда exchange
            if message.startswith("exchange"):
                parts = message.split()

                days = 1
                if len(parts) > 1:
                    days = int(parts[1])

                await log_exchange()

                data = await service.get_rates(days, ["USD", "EUR"])

                await ws.send(format_rates(data))
                continue

            # звичайний чат
            for client in clients:
                if client != ws:
                    await client.send(message)

    finally:
        clients.remove(ws)


async def main():
    async with websockets.serve(handler, "localhost", 8080):
        print("Chat started ws://localhost:8080")
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())