
import pandas as pd
import plotly.express as px
import streamlit as st


def display_dashboard(history):

    st.title("📊 INJEXIS Security Dashboard")

    if not history:
        st.info("No invoice scan records available yet.")
        return

    columns = [
        "ID",
        "Filename",
        "Vendor",
        "Risk Score",
        "Risk Level",
        "Vendor Status",
        "Scan Date"
    ]

    df = pd.DataFrame(history, columns=columns)

    total = len(df)

    high = (df["Risk Level"] == "HIGH").sum()
    medium = (df["Risk Level"] == "MEDIUM").sum()
    low = (df["Risk Level"] == "LOW").sum()

    verified = (
        df["Vendor Status"] == "BASIC CHECK PASSED"
    ).sum()

    # Metric cards
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Invoices", total)
    col2.metric("High Risk", int(high))
    col3.metric("Medium Risk", int(medium))

    col4, col5 = st.columns(2)

    col4.metric("Low Risk", int(low))
    col5.metric("Basic Vendor Checks Passed", int(verified))

    st.divider()

    # Risk distribution chart
    st.subheader("Invoice Risk Distribution")

    risk_data = pd.DataFrame({
        "Risk Level": ["HIGH", "MEDIUM", "LOW"],
        "Count": [int(high), int(medium), int(low)]
    })

    fig = px.pie(
        risk_data,
        names="Risk Level",
        values="Count",
        title="Risk Level Breakdown",
        hole=0.4
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Risk score chart
    st.subheader("Invoice Risk Scores")

    fig2 = px.bar(
        df,
        x="Filename",
        y="Risk Score",
        color="Risk Level",
        title="Risk Score by Invoice",
        hover_data=["Vendor"]
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # Recent history
    st.subheader("Recent Invoice Records")

    st.dataframe(
        df,
        use_container_width=True
    )
