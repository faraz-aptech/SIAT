import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

THRESHOLD = 75

st.set_page_config(page_title="Attendance Dashboard", layout="wide")

st.title("📊 Attendance Gap Detector Dashboard")

uploaded_file = st.file_uploader("Upload Attendance CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # ---------------- Calculation ----------------
    df["Percentage"] = (df["AttendedClasses"] / df["TotalClasses"]) * 100
    df["Deficit"] = ((THRESHOLD / 100) * df["TotalClasses"]) - df["AttendedClasses"]
    df["Deficit"] = df["Deficit"].apply(lambda x: max(0, int(x)))

    low_df = df[df["Percentage"] < THRESHOLD]

    # ---------------- Layout ----------------
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📋 All Students")
        st.dataframe(df, use_container_width=True)

    with col2:
        st.subheader("⚠️ Low Attendance")
        st.dataframe(low_df, use_container_width=True)

    # ---------------- GRAPH 1 ----------------
    st.subheader("📊 Attendance Chart")

    fig, ax = plt.subplots(figsize=(6, 3))  # smaller graph
    ax.bar(df["Name"], df["Percentage"], color="#4CAF50")
    ax.axhline(y=THRESHOLD, color="red", linestyle="--", linewidth=1)

    ax.set_ylabel("Attendance %")
    ax.set_xlabel("Students")
    ax.set_title("Overview")

    plt.xticks(rotation=45, ha="right", fontsize=8)
    ax.tick_params(axis='y', labelsize=8)

    st.pyplot(fig, use_container_width=False)

    # ---------------- GRAPH 2 ----------------
    st.subheader("🥧 Attendance Split")

    labels = ["Above 75%", "Below 75%"]
    sizes = [
        len(df[df["Percentage"] >= THRESHOLD]),
        len(df[df["Percentage"] < THRESHOLD])
    ]

    fig2, ax2 = plt.subplots(figsize=(4, 4))  # small pie chart
    ax2.pie(sizes, labels=labels, autopct="%1.0f%%", startangle=90)

    st.pyplot(fig2, use_container_width=False)

    # ---------------- WARNINGS ----------------
    st.subheader("🔔 Alerts")

    for _, row in low_df.iterrows():
        st.warning(f"{row['Name']} → {row['Percentage']:.1f}% (Below 75%)")

    # ---------------- DOWNLOAD ----------------
    st.download_button(
        "⬇ Download Report",
        df.to_csv(index=False),
        "attendance_report.csv",
        "text/csv"
    )

else:
    st.info("Please upload a CSV file to start analysis.")