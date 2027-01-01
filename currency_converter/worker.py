import httpx
import asyncio

from temporalio.client import Client
from temporalio.worker import Worker

from activity import ConversionActivity
from workflowClass import CurrencyConverter

async def main():
    client = await Client.connect(target_host="localhost:7233",namespace="default")

    # Run Worker
    async with httpx.AsyncClient() as session:
        activities = ConversionActivity(session=session)

        worker = Worker(
            client=client,
            task_queue="current-conversion",
            workflows=[CurrencyConverter],
            activities=[activities.fetch_rate]
        )

        print("Starting the Worker!")
        await worker.run()


if __name__ == "__main__":
    asyncio.run(main())