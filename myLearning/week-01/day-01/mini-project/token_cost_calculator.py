"""Estimate an LLM request cost from token counts and entered price rates.

The prices are entered by the user as USD per 1,000,000 tokens.
No API request is made and no provider prices are hard-coded.
"""

print("AI Token Usage and Cost Calculator")
print("Enter prices in USD per 1,000,000 tokens.\n")

input_tokens = int(input("Input tokens: "))
output_tokens = int(input("Output tokens: "))
input_price_per_million = float(input("Input price per 1M tokens (USD): "))
output_price_per_million = float(input("Output price per 1M tokens (USD): "))

input_cost = (input_tokens / 1_000_000) * input_price_per_million
output_cost = (output_tokens / 1_000_000) * output_price_per_million
total_cost = input_cost + output_cost
total_tokens = input_tokens + output_tokens

print("\n--- Usage summary ---")
print(f"Input tokens:  {input_tokens:,}")
print(f"Output tokens: {output_tokens:,}")
print(f"Total tokens:  {total_tokens:,}")
print(f"Input cost:    ${input_cost:.6f}")
print(f"Output cost:   ${output_cost:.6f}")
print(f"Total cost:    ${total_cost:.6f}")
