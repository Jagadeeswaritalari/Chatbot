import streamlit as st
import os

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage, AIMessage

# Gemini API Key
api_key = "AIzaSyB9x4cL_WzeHyx40HKSgEgZVzWNnExBj3k"

os.environ["GOOGLE_API_KEY"] = api_key

# Gemini Model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
    google_api_key=api_key
)

# Streamlit Config
st.set_page_config(page_title="Advanced AI Chatbot")

st.title("🤖 Advanced AI Chatbot")

# Session Memory
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display Previous Messages
for message in st.session_state.chat_history:

    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)

# User Input
user_input = st.chat_input("Ask something...")

if user_input:

    # Show User Message
    with st.chat_message("user"):
        st.write(user_input)

    # Save User Message
    st.session_state.chat_history.append(
        HumanMessage(content=user_input)
    )

    # Send FULL HISTORY to Gemini
    response = llm.invoke(st.session_state.chat_history)

    # Show AI Response
    with st.chat_message("assistant"):
        st.write(response.content)

    # Save AI Response
    st.session_state.chat_history.append(
        AIMessage(content=response.content)
    )