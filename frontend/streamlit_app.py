import streamlit as st
import requests

st.set_page_config(page_title="SAP Chatbot")

st.title("SAP Support Chatbot")

question = st.text_input("Enter SAP issue")

if st.button("Get Solution"):

    with st.spinner("Searching knowledge base..."):

        response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={"question": question}
        )

        data = response.json()

        st.success("Response Generated")

        st.subheader("Answer")
        st.write(data["answer"])

        st.subheader("Confidence Score")
        st.write(f"{data['confidence']} %")

        st.subheader("Top References")

        for ref in data["references"]:
            st.info(ref)