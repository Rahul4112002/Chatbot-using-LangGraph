# ================================
# Frontend: streamlit_frontend.py
# ================================

import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

# -------------------------------
# Step 1: Define Config (Thread ID)
# -------------------------------
# Each conversation gets a unique thread ID for persistence
CONFIG = {'configurable': {'thread_id': 'thread-1'}}

# -------------------------------
# Step 2: Initialize Session State
# -------------------------------
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []
    
# -------------------------------
# Step 3: Display Previous Messages
# -------------------------------
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])
        
# -------------------------------
# Step 4: Take User Input
# -------------------------------
user_input = st.chat_input('Type here')

if user_input:
    # Save user message in history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)

    # Send input to backend chatbot
    response = chatbot.invoke({'messages': [HumanMessage(content=user_input)]}, config=CONFIG)

    # Extract assistant’s reply
    ai_message = response['messages'][-1].content

    # Save assistant message in history
    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
    with st.chat_message('assistant'):
        st.text(ai_message)
        
        
