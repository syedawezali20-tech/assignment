import streamlit as st
import requests

st.title("AI Research Assistant")

question = st.text_input("Ask a question")

if st.button("Submit"):
    response = requests.post(
        "http://127.0.0.1:8000/ask/",
        json={"question": question}
    )

    data = response.json()

    st.write("### Planner")
    st.write(data["plan"])

    st.write("### Research")
    st.write(data["result"])

    st.write("### Final Answer")
    st.write(data["answer"])