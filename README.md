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

Yes, an AI version works well. An LLM call is slow, can fail and gives varying answers, so it belongs in an Activity. It practises the same Temporal skills.

## Exercise 2: Support Ticket Triage

**Problem:** A customer sends a complaint about an order. Classify it, look up the order, and draft a reply.

**Requirements**
- Input: `customer_name`, `order_id`, `message`
- Build a small local HTTP service that returns order details, with a 404 for unknown orders.
- Use three Activities:
  - `classify_ticket`: the LLM returns a category (`refund`, `delivery`, `other`) and an urgency
  - `get_order`: calls your service
  - `draft_reply`: the LLM writes a reply using the results above
- The Workflow passes results between steps and returns the category, urgency and reply.
- Validate the LLM's output. If the category isn't one of the three, fail the Activity so it retries.

**Practice tasks**
1. Stop the LLM or order service and start a ticket. Watch the retries, restart it and see recovery.
2. Send an unknown order ID. Make it fail without endless retries.
3. In the Event History, find the LLM's exact response. Restart the Worker and confirm that a completed Workflow doesn't call the LLM again.
4. List past Workflows and view one history using only the CLI.
5. With no Workflows running, add a rule that high-urgency tickets get an `escalate` flag. Restart the Worker and verify it.

**Which LLM:** [Ollama](https://ollama.com) with a small model is free and runs locally, if your machine can handle it. A hosted API works too, but keep the key in an environment variable and out of GitHub.

**Tip:** LLM calls can be slow, so start with a `start_to_close_timeout` of about 60 seconds.

Skip agent frameworks, tool calling and RAG for now, so that Temporal stays the focus. Get it working with a hard-coded fake LLM response first, then plug in the real model.

## Definition of done (for GitHub)
- A `README.md` with setup steps and commands to start the server, service, Worker and Workflow
- A dependency file, such as `requirements.txt`, `go.mod`, `package.json` or `pom.xml`
- A screenshot of one Event History per exercise
- Three or four lines on what surprised you