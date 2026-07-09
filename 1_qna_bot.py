from dotenv import load_dotenv
load_dotenv()
   

from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st
llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
st.title("🤖 AskBuddy - AI Q na Bot")
st.markdown("My Qna Bot with LangChain nad Google Gemini !")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role=message["role"]
    content=message["content"]
    st.chat_message(role).markdown(content)

query=st.chat_input(" Ask anything ?")
if query:
    st.session_state.messages.append({"role":"User" , "content":query})
    st.chat_message("User").markdown(query)
    res=llm.invoke(query)
    st.chat_message("AI").markdown(res.content)
    st.session_state.messages.append({"role":"AI" , "content":res.content})

