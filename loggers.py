from aiofile import async_open
from aiopath import AsyncPath
from datetime import datetime


LOG_FILE = AsyncPath("exchange.log")


async def log_exchange():
    async with async_open(LOG_FILE, "a") as f:
        await f.write(f"{datetime.now()} -> exchange command used\n")