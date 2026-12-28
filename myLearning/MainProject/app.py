
import sys
from pathlib import Path

import streamlit as st

# --------------------------------------------------
# Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="AI Engineering Learning Hub",
    page_icon="🤖",
    layout="wide"
)

PROJECT_DIR = (
    Path(__file__).resolve().parent.parent
    / "week-01"
    / "day-01"
    / "mini-project"
)

sys.path.insert(0, str(PROJECT_DIR))

from ai_cost_calculator import calculate_cost


# --------------------------------------------------
# Sidebar Navigation
# --------------------------------------------------

st.sidebar.title("🤖 AI Engineering Hub")
st.sidebar.caption("Learn | Build | Experiment")

selected_project = st.sidebar.selectbox(
    "Choose a Mini Project",
    [
        "Day 01 - AI API Cost Calculator",
    ]
)

st.sidebar.divider()
st.sidebar.caption("More projects will be added here.")


# --------------------------------------------------
# Main Header
# --------------------------------------------------

st.title("🚀 AI Engineering Learning Hub")

st.markdown(
    "A collection of practical projects built "
    "through my AI Engineering learning journey."
)

st.divider()


# --------------------------------------------------
# Navigation Tabs
# --------------------------------------------------

overview_tab, project_tab, formula_tab = st.tabs(
    ["🏠 Overview", "🛠️ Mini Project", "📘 How It Works"]
)


# --------------------------------------------------
# Overview
# --------------------------------------------------

with overview_tab:

    st.subheader("Welcome to My Learning Hub")

    st.write(
        "This application brings all my AI Engineering "
        "mini-projects together in one place."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Learning Journey", "Week 01")
    col2.metric("Projects Built", "01")
    col3.metric("Deployment", "Streamlit")

    st.divider()

    st.subheader("Current Projects")

    st.markdown(
        """
        **Day 01 — AI API Cost Calculator**

        Estimate input token costs, output token costs,
        total API expenses, and monthly usage costs.
        """
    )


# --------------------------------------------------
# Day 01 Mini Project
# --------------------------------------------------

with project_tab:

    st.subheader("💰 AI API Cost Calculator")

    st.write(
        "Estimate your AI model API usage costs "
        "and calculate your monthly expenses."
    )

    st.caption("Week 01 | Day 01 | Mini Project")

    st.divider()

    st.subheader("Configure Your Usage")

    col1, col2 = st.columns(2)

    with col1:
        input_tokens = st.number_input(
            "Input Tokens",
            min_value=0,
            value=2500,
            step=100
        )

        input_price = st.number_input(
            "Input Price / 1M Tokens ($)",
            min_value=0.0,
            value=0.50,
            step=0.10
        )

    with col2:
        output_tokens = st.number_input(
            "Output Tokens",
            min_value=0,
            value=800,
            step=100
        )

        output_price = st.number_input(
            "Output Price / 1M Tokens ($)",
            min_value=0.0,
            value=2.00,
            step=0.10
        )

    monthly_requests = st.number_input(
        "Monthly API Requests",
        min_value=0,
        value=10000,
        step=1000
    )

    result = calculate_cost(
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        input_price=input_price,
        output_price=output_price
    )

    monthly_cost = (
        result["total_cost"] * monthly_requests
    )

    st.divider()

    st.subheader("📊 Cost Estimation")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Input Cost",
        f"${result['input_cost']:.6f}"
    )

    col2.metric(
        "Output Cost",
        f"${result['output_cost']:.6f}"
    )

    col3.metric(
        "Cost Per Request",
        f"${result['total_cost']:.6f}"
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Tokens",
        f"{result['total_tokens']:,}"
    )

    col2.metric(
        "Estimated Monthly Cost",
        f"${monthly_cost:,.2f}"
    )

    st.divider()

    st.subheader("Usage Report")

    st.write(f"Input Tokens: {input_tokens:,}")
    st.write(f"Output Tokens: {output_tokens:,}")
    st.write(f"Monthly Requests: {monthly_requests:,}")

    st.info(
        f"Estimated monthly API cost: ${monthly_cost:,.2f}"
    )


# --------------------------------------------------
# Formula and Explanation
# --------------------------------------------------

with formula_tab:

    st.subheader("Understanding the Calculation")

    st.markdown("**Input Token Cost**")

    st.latex(
        r"\text{Input Cost} = "
        r"\frac{\text{Input Tokens} \times "
        r"\text{Input Price}}{1,000,000}"
    )

    st.markdown("**Output Token Cost**")

    st.latex(
        r"\text{Output Cost} = "
        r"\frac{\text{Output Tokens} \times "
        r"\text{Output Price}}{1,000,000}"
    )

    st.markdown("**Total API Cost**")

    st.latex(
        r"\text{Total Cost} = "
        r"\text{Input Cost} + \text{Output Cost}"
    )

    st.markdown("**Monthly Cost**")

    st.latex(
        r"\text{Monthly Cost} = "
        r"\text{Cost Per Request} \times "
        r"\text{Monthly Requests}"
    )


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.divider()

st.caption(
    "AI Engineering Learning Journey | "
    "Built with Python and Streamlit"
)
