
import streamlit as st
from ai_cost_calculator import calculate_cost

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="AI Cost Calculator",
    page_icon="💰",
    layout="wide"
)

# -----------------------------
# Default Values
# -----------------------------

DEFAULTS = {
    "input_tokens": 2500,
    "output_tokens": 800,
    "input_price": 0.50,
    "output_price": 2.00,
    "monthly_requests": 10000
}


def reset_values():
    for key, value in DEFAULTS.items():
        st.session_state[key] = value


# Initialize session state
for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


# -----------------------------
# Application Header
# -----------------------------

st.title("💰 AI API Cost Calculator")

st.markdown(
    "Estimate your AI model API usage costs "
    "and calculate your monthly expenses."
)

st.caption("Day 01 | AI Engineering Learning Series")

st.divider()

# -----------------------------
# User Inputs
# -----------------------------

st.subheader("⚙️ Configure Your Usage")

col1, col2 = st.columns(2)

with col1:
    st.number_input(
        "Input Tokens",
        min_value=0,
        step=100,
        key="input_tokens"
    )

    st.number_input(
        "Input Price / 1M Tokens ($)",
        min_value=0.0,
        step=0.10,
        key="input_price"
    )

with col2:
    st.number_input(
        "Output Tokens",
        min_value=0,
        step=100,
        key="output_tokens"
    )

    st.number_input(
        "Output Price / 1M Tokens ($)",
        min_value=0.0,
        step=0.10,
        key="output_price"
    )

st.number_input(
    "Monthly API Requests",
    min_value=0,
    step=1000,
    key="monthly_requests"
)

# -----------------------------
# Calculate Cost
# -----------------------------

result = calculate_cost(
    input_tokens=st.session_state.input_tokens,
    output_tokens=st.session_state.output_tokens,
    input_price=st.session_state.input_price,
    output_price=st.session_state.output_price
)

monthly_cost = (
    result["total_cost"] *
    st.session_state.monthly_requests
)

# -----------------------------
# Results
# -----------------------------

st.divider()

st.subheader("📊 Cost Estimation")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Input Cost",
        f"${result['input_cost']:.6f}"
    )

with col2:
    st.metric(
        "Output Cost",
        f"${result['output_cost']:.6f}"
    )

with col3:
    st.metric(
        "Cost Per Request",
        f"${result['total_cost']:.6f}"
    )

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Tokens",
        f"{result['total_tokens']:,}"
    )

with col2:
    st.metric(
        "Estimated Monthly Cost",
        f"${monthly_cost:,.2f}"
    )

# -----------------------------
# Usage Breakdown
# -----------------------------

st.subheader("📋 Usage Report")

st.write(f"**Input Tokens:** {st.session_state.input_tokens:,}")
st.write(f"**Output Tokens:** {st.session_state.output_tokens:,}")
st.write(f"**Monthly Requests:** {st.session_state.monthly_requests:,}")

st.info(
    f"Estimated monthly token cost: ${monthly_cost:,.2f}"
)

# -----------------------------
# Formula
# -----------------------------

with st.expander("Understand the calculation"):
    st.latex(
        r"C = \frac{T_iP_i + T_oP_o}{1,000,000}"
    )

    st.write("Input cost =", f"${result['input_cost']:.6f}")
    st.write("Output cost =", f"${result['output_cost']:.6f}")
    st.write("Total cost =", f"${result['total_cost']:.6f}")

# -----------------------------
# Reset Button
# -----------------------------

st.button(
    "🔄 Reset Values",
    on_click=reset_values
)

st.caption(
    "Note: Example prices are hypothetical. "
    "This prototype excludes hosting, databases, "
    "tools, retries and other operational expenses."
)
