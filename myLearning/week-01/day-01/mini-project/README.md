# Mini-project — AI Token Usage and Cost Calculator
Problem statement
An AI product developer wants to estimate the cost of a model request based on input and output token usage.
Formula
\[
C=\frac{T_iP_i+T_oP_o}{1,000,000}
\]

Where:
- \(T_i\) = Input tokens.
- \(T_o\) = Output tokens.
- \(P_i\) = Price per million input tokens.
- \(P_o\) = Price per million output tokens.
Create a file called ai_cost_calculator.py.

## Goal

Create a small command-line calculator that estimates the cost of one model request from its input-token count, output-token count, and the model's published prices.

This project uses **sample values entered by you**. It does not call an AI API and it does not contain current provider pricing. Check the provider's official pricing page and enter the applicable rates yourself.

## Run it

From the `day-01` folder, activate your virtual environment if you use one, then run:

```bash
python mini-project/token_cost_calculator.py
```

The program asks for:

- Input token count
- Output token count
- Input price per 1,000,000 tokens (USD)
- Output price per 1,000,000 tokens (USD)

It calculates the estimated input cost, output cost, and total cost.

## Formula

```text
input cost  = input tokens  / 1,000,000 × input price per 1M tokens
output cost = output tokens / 1,000,000 × output price per 1M tokens
total cost  = input cost + output cost
```

## Example test values

For a practice run only, enter:

- Input tokens: `1500`
- Output tokens: `500`
- Input price per 1M tokens: `2.00`
- Output price per 1M tokens: `8.00`

Expected total: `$0.007000`.

These are **illustrative test rates**, not a claim about any provider's current pricing.

## Stretch challenges

1. Add a check that rejects negative token counts and negative prices.
2. Let the user calculate costs for several requests.
3. Display the input/output token ratio.
4. Add a currency option after you learn how to work with APIs and exchange rates.
