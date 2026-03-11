import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Talking Rabbitt AI", layout="wide")

st.title("🐰 Talking Rabbitt – Talk to Your Data")
st.write("Upload your CSV file and ask questions about the data.")

# Upload CSV
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:

    # Read dataset
    df = pd.read_csv(uploaded_file)

    st.subheader("Preview of Data")
    st.dataframe(df)

    # Ask question
    question = st.text_input("Ask a question about your data")

    if question:

        question_lower = question.lower()

        if "total revenue" in question_lower:
            total = df["Revenue"].sum()
            st.write(f"Total Revenue: {total}")

        elif "average revenue" in question_lower:
            avg = df["Revenue"].mean()
            st.write(f"Average Revenue: {avg}")

        elif "highest revenue" in question_lower:
            max_rev = df["Revenue"].max()
            st.write(f"Highest Revenue: {max_rev}")

        elif "lowest revenue" in question_lower:
            min_rev = df["Revenue"].min()
            st.write(f"Lowest Revenue: {min_rev}")

        elif "show data" in question_lower:
            st.dataframe(df)

        elif "chart" in question_lower:

            st.subheader("Revenue Chart")

            fig, ax = plt.subplots()
            df.plot(x=df.columns[0], y="Revenue", kind="bar", ax=ax)

            st.pyplot(fig)

        else:
            st.write("Sorry, I cannot answer that yet.")