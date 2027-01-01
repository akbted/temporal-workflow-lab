from temporalio import workflow
from datetime import timedelta
from models import ConversionInput, ConversionResult, ExchangeRate

with workflow.unsafe.imports_passed_through():
    from activity import ConversionActivity

@workflow.defn
class CurrencyConverter:

    @workflow.run
    async def run_workflow(self, data: ConversionInput):
        # amount = data.amount
        # source_curr = data.base
        # target_curr = data.target


        # result = await workflow.execute_activity_method(ConversionActivity.convert, args=[amount, source_curr, target_curr], start_to_close_timeout=timedelta(seconds=5))

        result: ExchangeRate = await workflow.execute_activity_method(ConversionActivity.fetch_rate, data, start_to_close_timeout=timedelta(seconds=10))

        return ConversionResult(
            amount=data.amount,
            rate=result.rate,
            converted_amount=round(data.amount * result.rate, 2),
            rate_date=result.date
        )

    
