import httpx
import asyncio

from workflowClass import CurrencyConverter
from temporalio.client import Client
from models import ConversionInput

async def workflow_main():
    client = await Client.connect(target_host="localhost:7233")

    payload = ConversionInput(amount=100.0, base="USD", target="INR")

    handle = await client.start_workflow(
        CurrencyConverter.run_workflow,
        payload,
        id="currency_conversion-03",
        task_queue="current-conversion"
    )

    print(f"Started workflow. Workflow ID: {handle.id}, RunID {handle.result_run_id}")

    result = await handle.result()

    print(f"Result: {result}")

if __name__ == "__main__":
    asyncio.run(workflow_main())