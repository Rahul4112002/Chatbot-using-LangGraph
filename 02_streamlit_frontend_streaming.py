import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

# Thread config (unique id for persistence)
CONFIG = {'configurable': {'thread_id': 'thread-1'}}

# Initialize session history if not exists
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []
    
# Display old messages
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])
        
# Chat input box
user_input = st.chat_input('Type here')

if user_input:
    # Save user msg
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)
        
    # Stream assistant response
    with st.chat_message('assistant'):
        ai_message = st.write_stream(
            message_chunk.content for message_chunk, metadata in chatbot.stream(
                {'messages': [HumanMessage(content=user_input)]},
                config={'configurable': {'thread_id': 'thread-1'}},
                stream_mode='messages'
            )
        )

    # Save assistant msg
    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})