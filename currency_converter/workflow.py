from temporalio import workflow

@workflow.defn
class CurrencyConverter:

    @workflow.run
    def run_workflow(amount: float, from_currency: str, to_currency: str):
        pass