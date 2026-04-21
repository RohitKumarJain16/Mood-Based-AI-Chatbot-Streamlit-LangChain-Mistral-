import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

# Load env
load_dotenv()

# Page config
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS (professional styling)
st.markdown("""
<style>
body {
    background-color: #0f172a;
}
.main {
    background-color: #0f172a;
}
.chat-container {
    max-width: 800px;
    margin: auto;
}
.chat-bubble-user {
    background-color: #2563eb;
    color: white;
    padding: 10px 15px;
    border-radius: 12px;
    margin: 5px 0;
    text-align: right;
}
.chat-bubble-bot {
    background-color: #1e293b;
    color: white;
    padding: 10px 15px;
    border-radius: 12px;
    margin: 5px 0;
    text-align: left;
}
.header {
    text-align: center;
    font-size: 28px;
    font-weight: bold;
    margin-bottom: 10px;
}
.subheader {
    text-align: center;
    color: gray;
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# Model
model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.9
)

# Header
st.markdown('<div class="header">🤖 Smart AI Chatbot</div>', unsafe_allow_html=True)
st.markdown('<div class="subheader">Mood-based intelligent assistant</div>', unsafe_allow_html=True)

# Sidebar (clean control panel)
with st.sidebar:
    st.title("⚙️ Settings")

    mode_option = st.selectbox(
        "Choose Mode",
        ["😢 Sad", "😂 Funny", "😡 Angry"]
    )

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Mode logic
if mode_option == "😢 Sad":
    system_prompt = "You are a sad AI. Respond in a gloomy, low-energy tone."
elif mode_option == "😂 Funny":
    system_prompt = "You are a witty, funny AI. Always respond humorously."
elif mode_option == "😡 Angry":
    system_prompt = "You are an angry AI. Respond with sarcasm, irritation, and attitude."

# Initialize memory
if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=system_prompt)]

# Reset system message if mode changes
if st.session_state.messages and isinstance(st.session_state.messages[0], SystemMessage):
    st.session_state.messages[0] = SystemMessage(content=system_prompt)

# Chat container
st.markdown('<div class="chat-container">', unsafe_allow_html=True)

# Display chat
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        st.markdown(f'<div class="chat-bubble-user">{msg.content}</div>', unsafe_allow_html=True)
    elif isinstance(msg, AIMessage):
        st.markdown(f'<div class="chat-bubble-bot">{msg.content}</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Input area (fixed bottom feel)
user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append(HumanMessage(content=user_input))

    response = model.invoke(st.session_state.messages)

    st.session_state.messages.append(AIMessage(content=response.content))

    st.rerun()