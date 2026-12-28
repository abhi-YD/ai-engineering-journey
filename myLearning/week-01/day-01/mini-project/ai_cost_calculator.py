
# AI API Usage and Cost Calculator

def calculate_cost(
    input_tokens: int,
    output_tokens: int,
    input_price: float,
    output_price: float
) -> dict:

    # Calculate total tokens
    total_tokens = input_tokens + output_tokens

    # Calculate input and output costs
    input_cost = (input_tokens / 1_000_000) * input_price
    output_cost = (output_tokens / 1_000_000) * output_price

    # Calculate total cost
    total_cost = input_cost + output_cost

    # Return results
    return {
        "total_tokens": total_tokens,
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total_cost": total_cost
    }
