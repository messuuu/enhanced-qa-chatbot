import streamlit as st
from app import generate_response
import uuid
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
st.set_page_config(page_title="Enhanced Q&A Chatbot", page_icon=":robot_face:")
st.title("enhanced q-a chatbot")
question = st.text_input("Ask a question:")
engine=st.selectbox("select the model",["mistral","llama3","gemma3"])
temprature = st.slider("Temperature", 0.0, 1.0, 0.7)
max_tokens = st.slider("Max Tokens", 50, 300, 150)
if st.button("generate response") and question:
    with st.spinner("thinking..."):
        response=generate_response(question=question,engine=engine,temperature=temprature,max_tokens=max_tokens,session_id=st.session_state.session_id)
        st.markdown("### 💬 Answer")
        st.write(response)