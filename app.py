import os

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

GEMINI_API = os.getenv("GEMINI_API")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")

st.set_page_config(
    page_title="LLMOPS",
    page_icon="🤖",
    layout="centered",
)

if not GEMINI_API or not GEMINI_MODEL:
    st.error(
        "Please set the GEMINI_API and GEMINI_MODEL environment variables in the .env file."
    )
    st.stop()

st.title("AI Support Copilot")
st.caption("Your AI-powered customer support assistant")

client = genai.Client(api_key=GEMINI_API)
question = st.text_area("Ask a question about your product or service:", height=100)

if st.button("Generate Answer"):
    if not question.strip():
        st.warning("Please enter a question before generating an answer.")
    else:
        with st.spinner("Generating answer..."):
            try:
                response = client.models.generate_content(
                    model=GEMINI_MODEL,
                    contents=question,
                    config=types.GenerateContentConfig(
                        temperature=0.7,
                        max_output_tokens=500,
                    ),
                )
                answer = response.text

                if answer:
                    st.success("Answer generated successfully!")
                    st.text_area("Answer:", value=answer, height=200)
                else:
                    st.error("The model returned an empty response.")
            except Exception as error:
                st.error(f"An error occurred while generating the answer: {error}")