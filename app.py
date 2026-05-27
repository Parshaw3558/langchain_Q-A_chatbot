from dotenv import load_dotenv
from langchain_groq import ChatGroq
import streamlit as st

# Load environment variables from .env
load_dotenv()

# Function to get response from Groq
def get_groq_response(question):
    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.5
    )

    response = llm.invoke(question)
    return response.content

# Initialize Streamlit app
st.set_page_config(page_title="Q&A Demo")

st.header("LangChain Application Using Groq")

# Input box
input_text = st.text_input("Input:", key="input")

# Button
submit = st.button("Ask the Question")

# Generate response when button is clicked
if submit and input_text:
    response = get_groq_response(input_text)

    st.subheader("The Response is")
    st.write(response)