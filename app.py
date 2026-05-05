import streamlit as st
import subprocess
import pandas as pd
import os

st.title("AI-Based Smart Exam Proctoring System")

st.write("Real-time monitoring system using Computer Vision")

# ▶️ START PROCTORING
if st.button("Start Proctoring"):

    # 🧹 Clear old report
    with open("report.txt", "w") as f:
        f.write("=== New Proctoring Session ===\n")

    st.write("Launching system...")
    subprocess.run(["python", "main.py"])

    st.success("Proctoring finished! Refreshing data...")
    st.rerun()


# 📄 VIEW REPORT
if st.button("View Report"):
    if os.path.exists("report.txt"):
        with open("report.txt", "r") as f:
            data = f.read()
            st.text(data)
    else:
        st.write("No report found yet.")


# SHOW ANALYTICS
if os.path.exists("report.txt"):
    with open("report.txt", "r") as f:
        lines = f.readlines()

    # Remove header line if present
    lines = [line for line in lines if "===" not in line]

    st.write("📊 Total Suspicious Events:", len(lines))

    if len(lines) > 0:
        event_numbers = list(range(1, len(lines) + 1))
        df = pd.DataFrame(event_numbers, columns=["Events"])

        st.line_chart(df)
    else:
        st.write("No suspicious activity recorded.")

else:
    st.write("No data available yet.")