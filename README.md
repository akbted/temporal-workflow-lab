## Exercise 1: Currency Converter

**Problem:** Given an amount, a source currency and a target currency (e.g. `100 USD → INR`), return the converted amount using a live exchange rate.

**Requirements**
- The Workflow takes **one input object** (`amount`, `from_currency`, `to_currency`).
- An Activity fetches the rate from an external API. [Frankfurter](https://frankfurter.dev) needs no API key: `https://api.frankfurter.dev/v1/latest?base=USD&symbols=INR`
- The Workflow returns the original amount, rate, converted amount and rate date.
- Write a Worker, and a separate starter program that runs the Workflow and prints the result.

**Practice tasks**
1. Run it from your code, then from the `temporal` CLI.
2. Stop the Worker, start a Workflow, and find it as `Running` in the Web UI. Restart the Worker and watch it complete.
3. Find the Workflow and Activity inputs and outputs in the Event History.
4. Change the output to round to 2 decimals, restart the Worker, and run it again.

## Exercise 2: Order Invoice Generator

**Problem:** A customer orders some items. Check each item's price, calculate the total, and generate an invoice.

**Requirements**
- Input: customer name and a list of `{item_id, quantity}`.
- Build a **small local HTTP service** that returns an item's price, with a 404 for unknown items.
- Use at least these Activities:
  - `get_price`: calls your service
  - `calculate_total`: applies 18% GST
  - `create_invoice`: returns an invoice ID and summary text
- The Workflow passes each Activity's result into the next step.

**Practice tasks**
1. Stop the price service and start an order. Watch the Activity retry in the Web UI, then restart the service and see it recover.
2. Order an unknown item. Observe what happens, and explain it in your README. Terminate the Workflow if it keeps retrying.
3. List past Workflows and view one history using only the CLI.
4. With no Workflows running, add a discount for orders above ₹5,000, restart the Worker, and verify it.

## Definition of done (for GitHub)
- A `README.md` with setup steps and commands to start the server, service, Worker and Workflow
- A dependency file, such as `requirements.txt`, `go.mod`, `package.json` or `pom.xml`
- A screenshot of one Event History per exercise
- Three or four lines on what surprised you