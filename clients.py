import aiohttp


class PrivatApiClient:
    BASE_URL = "https://api.privatbank.ua/p24api/exchange_rates"

    async def fetch(self, date: str) -> dict:
        params = {"date": date}

        async with aiohttp.ClientSession() as session:
            async with session.get(self.BASE_URL, params=params) as resp:
                resp.raise_for_status()
                return await resp.json()