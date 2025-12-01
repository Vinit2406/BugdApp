import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Embedded Dataset (converted from your Excel file)
# -----------------------------
data_json = [
    {"Year": 2014, "Budget": 179, "Revenue": 155},
    {"Year": 2015, "Budget": 188, "Revenue": 162},
    {"Year": 2016, "Budget": 200, "Revenue": 175},
    {"Year": 2017, "Budget": 215, "Revenue": 190},
    {"Year": 2018, "Budget": 230, "Revenue": 205},
    {"Year": 2019, "Budget": 245, "Revenue": 220},
    {"Year": 2020, "Budget": 260, "Revenue": 210},
    {"Year": 2021, "Budget": 275, "Revenue": 225},
    {"Year": 2022, "Budget": 290, "Revenue": 240},
    {"Year": 2023, "Budget": 310, "Revenue": 260},
    {"Year": 2024, "Budget": 325, "Revenue": 280},
    {"Year": 2025, "Budget": 340, "Revenue": 295}
]

df = pd.DataFrame(data_json)

# ---------------------------------------
# Sidebar Theme Toggle
# ---------------------------------------
st.sidebar.title("⚙️ Settings")
theme = st.sidebar.radio("Theme Mode", ["Light", "Dark"])

if theme == "Dark":
    st.markdown("""
        <style>
            body {
                background-color: #0e1117;
                color: white;
            }
        </style>
    """, unsafe_allow_html=True)

# ---------------------------------------
# App Title
# ---------------------------------------
st.title("📊 Budget Analysis Dashboard (2014–2025)")
st.write("A clean, minimal & interactive dashboard built using Streamlit.")

# ---------------------------------------
# Navigation Sidebar
# ---------------------------------------
menu = st.sidebar.selectbox(
    "Navigate",
    ["Overview", "Trends", "Comparison", "Raw Data"]
)

# ---------------------------------------
# Page 1: Overview
# ---------------------------------------
if menu == "Overview":
    st.subheader("📌 Key Highlights")

    total_budget = df["Budget"].sum()
    total_revenue = df["Revenue"].sum()
    growth = round(((df.iloc[-1]["Budget"] - df.iloc[0]["Budget"]) / df.iloc[0]["Budget"]) * 100, 2)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Budget (2014–2025)", f"{total_budget}")
    col2.metric("Total Revenue", f"{total_revenue}")
    col3.metric("Budget Growth", f"{growth}%")

    st.write("---")
    st.write("### 📈 Budget Over Years")
    fig = px.line(df, x="Year", y="Budget", markers=True)
    st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------
# Page 2: Trends
# ---------------------------------------
elif menu == "Trends":
    st.subheader("📉 Trend Lines")

    option = st.selectbox("Select Variable", ["Budget", "Revenue"])

    fig = px.area(
        df,
        x="Year",
        y=option,
        markers=True,
        title=f"{option} Trend (2014–2025)"
    )
    st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------
# Page 3: Comparison
# ---------------------------------------
elif menu == "Comparison":
    st.subheader("📊 Budget vs Revenue")

    fig = px.bar(
        df,
        x="Year",
        y=["Budget", "Revenue"],
        barmode="group",
        title="Budget vs Revenue Comparison"
    )
    st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------
# Page 4: Raw Data
# ---------------------------------------
elif menu == "Raw Data":
    st.subheader("📄 Dataset")
    st.dataframe(df, use_container_width=True)

    st.download_button(
        "⬇️ Download CSV",
        df.to_csv(index=False),
        file_name="budget_data.csv",
        mime="text/csv"
    )
