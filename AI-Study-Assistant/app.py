import streamlit as st
from google import genai

st.title("🤖 AI Study Assistant")
st.write("Ask a question and get a simple AI explanation.")

api_key = st.text_input(
    "Enter your Gemini API Key",
    type="password"
)

question = st.text_area(
    "What do you want to learn?",
    placeholder="Example: Explain Python loops in simple words."
)

if st.button("Ask AI"):

    if not api_key:
        st.warning("Please enter your Gemini API key.")

    elif not question:
        st.warning("Please enter a question.")

    else:
        try:
            client = genai.Client(api_key=api_key)

            prompt = f"""
You are a helpful study assistant.

Explain the following topic in very simple language.
Give a small example if useful.

Question:
{question}
"""

            response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt
            )

            st.subheader("📚 AI Answer")
            st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")