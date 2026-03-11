import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from openai import OpenAI

# Add your new API key
client = OpenAI(api_key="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")

st.title("Talking Rabbitt 🐰")
st.write("Upload your sales CSV and ask questions about your data.")

uploaded_file = st.file_uploader("Upload your sales CSV", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Data Preview")
    st.write(df.head())

    question = st.text_input("Ask a question about your data")

    if question:

        q = question.lower()

        # Highest revenue
        if "highest" in q or "max" in q:
            region = df.groupby("Region")["Revenue"].sum().idxmax()
            value = df.groupby("Region")["Revenue"].sum().max()
            st.success(f"{region} region has the highest revenue: {value}")

        # Lowest revenue
        elif "lowest" in q or "min" in q:
            region = df.groupby("Region")["Revenue"].sum().idxmin()
            value = df.groupby("Region")["Revenue"].sum().min()
            st.success(f"{region} region has the lowest revenue: {value}")

        # Total revenue
        elif "total" in q:
            total = df["Revenue"].sum()
            st.success(f"Total revenue is {total}")

        # Average revenue
        elif "average" in q or "mean" in q:
            avg = df["Revenue"].mean()
            st.success(f"Average revenue is {avg}")

        # Chart request
        elif "chart" in q or "graph" in q or "plot" in q:
            st.subheader("Revenue by Region")
            chart = df.groupby("Region")["Revenue"].sum()
            st.bar_chart(chart)

        # AI Answer
        else:
            data_text = df.to_string()

            prompt = f"""
            You are a business data analyst.

            Dataset:
            {data_text}

            Answer this question clearly and give insights:
            {question}
            """

            try:
                response = client.responses.create(
                    model="gpt-4o-mini",
                    input=prompt
                )

                answer = response.output[0].content[0].text

                st.subheader("AI Answer")
                st.write(answer)

                # AI Insight Chart
                st.subheader("Revenue by Region")
                chart = df.groupby("Region")["Revenue"].sum()
                st.bar_chart(chart)

            except:
                st.error("AI service unavailable. Please try again.")

    # Default chart
    st.subheader("Revenue by Region")
    chart = df.groupby("Region")["Revenue"].sum()
    st.bar_chart(chart)

else:
    st.info("Please upload a CSV file to continue.")