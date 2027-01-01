from temporalio import activity
from models import ConversionInput, ExchangeRate
from temporalio.exceptions import ApplicationError

CONVERTER_BASE_API = "https://api.frankfurter.dev/v1/"


class ConversionActivity:
    def __init__(self, session):
        self.session = session

    # @activity.defn
    # async def convert(self, amount: float, source_curr: str, target_curr: str):
    #     result = await self.fetch_rate(source_curr, target_curr)
    #     converted_amount = result * amount
    #     return converted_amount

    # # Utility Function
    # async def fetch_rate(self, source_curr: str, target_curr: str):
    #     # url = CONVERTER_BASE_API / f"latest?base={source_curr}&symbols={target_curr}"
    #     url = f"{CONVERTER_BASE_API.rstrip('/')}/latest?base={source_curr}&symbols={target_curr}"

    #     response = await self.session.get(url)
    #     response.raise_for_status()
    #     data = response.json()
    #     return data["rates"][target_curr]

    @activity.defn
    async def fetch_rate(self, data: ConversionInput) -> ExchangeRate:
        source_curr = data.base
        target_curr = data.target
        url = f"{CONVERTER_BASE_API.rstrip('/')}/latest?base={source_curr}&symbols={target_curr}"
        response = await self.session.get(url)
        if response.status_code in (400, 404, 422):
            raise ApplicationError(
                f"Bad currency request: {data.base} -> {data.target}",
                non_retryable=True,
            )
        response.raise_for_status()
        body = response.json()
        return ExchangeRate(rate=float(body["rates"][data.target]), date=body["date"])














