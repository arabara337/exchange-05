from datetime import datetime, timedelta


class ExchangeService:
    MAX_DAYS = 10

    def __init__(self, client):
        self.client = client

    async def get_rates(self, days: int, currencies: list[str]):
        if days < 1 or days > self.MAX_DAYS:
            raise ValueError(f"Days must be 1–{self.MAX_DAYS}")

        results = []

        for i in range(days):
            date = (datetime.now() - timedelta(days=i)).strftime("%d.%m.%Y")

            data = await self.client.fetch(date)

            day_rates = {}

            for r in data.get("exchangeRate", []):
                if r.get("currency") in currencies:
                    day_rates[r["currency"]] = {
                        "sale": r.get("saleRate"),
                        "purchase": r.get("purchaseRate"),
                    }

            results.append({date: day_rates})

        return results