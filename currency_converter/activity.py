from temporalio import activity

CONVERTER_BASE_API = "https://api.frankfurter.dev/v1/"


class ConversionActivity:
    def __init__(self, session):
        self.session = session

    @activity.defn
    async def convert(self, source_curr: str, target_curr: str):
        result = self.fetch_rate(source_curr, target_curr)

        result.get("rates").get("INR")
        return result

    # Utility Function
    async def fetch_rate(self, source_curr: str, target_curr: str):

        url = CONVERTER_BASE_API / f"latest?base={source_curr}&symbols={target_curr}"


        async with self.session.get(url) as response:
            response.raise_for_status()
            return await response.json()








