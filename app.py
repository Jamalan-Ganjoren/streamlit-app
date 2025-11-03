import streamlit as st
from groq import Groq

# --- Streamlit UI ---
st.set_page_config(page_title="Groq Chat", page_icon="⚡", layout="centered")

st.title("⚡ Groq Chatbot")
st.write("Chat with the **Groq LLM** using the `openai/gpt-oss-20b` model.")

# --- Input area ---
user_input = st.text_area("Enter your message:", "", height=150)
submit = st.button("Send")

# --- API Key ---
# You can optionally store your API key in Streamlit secrets or environment variables.
api_key = st.text_input("Enter your Groq API Key:", type="password")

if submit and user_input:
    if not api_key:
        st.error("Please enter your Groq API Key.")
    else:
        try:
            # Initialize client
            client = Groq(api_key=api_key)

            # Create streaming chat completion
            with st.chat_message("assistant"):
                placeholder = st.empty()
                collected_text = ""

                completion = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {"role": "user", "content": user_input}
                    ],
                    temperature=1,
                    max_completion_tokens=8192,
                    top_p=1,
                    reasoning_effort="medium",
                    stream=True,
                )

                for chunk in completion:
                    content = chunk.choices[0].delta.content or ""
                    collected_text += content
                    placeholder.markdown(collected_text + "▌")
                
                placeholder.markdown(collected_text)
        except Exception as e:
            st.error(f"Error: {str(e)}")
