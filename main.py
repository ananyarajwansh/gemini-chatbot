import os

import streamlit as st
from dotenv import load_dotenv
import google.generativeai as gen_ai


# Load environment variables
load_dotenv()

# Configure Streamlit page settings
st.set_page_config(
    page_title="Chat with Gemini-Pro!",
    page_icon=":sparkles:",  # Favicon emoji
    layout="centered",  # Page layout option
)

# Custom CSS for a premium, interactive UI
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;800&display=swap');

    /* Apply global font and background */
    .stApp {
        font-family: 'Inter', sans-serif;
        background: radial-gradient(circle at top left, #4a192c 0%, #2C2E39 40%, #1a1a24 100%);
        background-attachment: fixed;
    }

    /* Hide standard header and footer */
    header {visibility: hidden;}
    footer {visibility: hidden;}

    /* Chat message container styling */
    .stChatMessage {
        background: rgba(20, 22, 28, 0.6) !important;
        backdrop-filter: blur(12px) !important;
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
        border-radius: 16px !important;
        padding: 1.5rem !important;
        margin-bottom: 1rem !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06) !important;
    }

    /* Hover effect for interactivity */
    .stChatMessage:hover {
        transform: translateY(-4px) !important;
        box-shadow: 0 10px 20px -3px rgba(216, 18, 91, 0.2), 0 4px 6px -2px rgba(216, 18, 91, 0.1) !important;
        border-color: #D8125B !important;
        background: rgba(20, 22, 28, 0.8) !important;
    }

    /* Gradient header styling */
    .gradient-header {
        background: linear-gradient(135deg, #D8125B, #ff4d85, #D8125B);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 4rem;
        font-weight: 800;
        text-align: center;
        margin-bottom: 0.25rem;
        margin-top: 1rem;
        animation: shine 4s linear infinite;
    }

    @keyframes shine {
        to {
            background-position: 200% center;
        }
    }

    .subtitle {
        color: #e2e8f0;
        text-align: center;
        font-size: 1.2rem;
        margin-bottom: 3rem;
        font-weight: 400;
    }
    
    /* Input field styling overrides to fix white background and bottom block */
    [data-testid="stBottom"], 
    [data-testid="stBottom"] > div, 
    [data-testid="stBottomBlockContainer"],
    .stBottomBlockContainer,
    .stBottom {
        background-color: transparent !important;
        background: transparent !important;
    }

    div[data-testid="stChatInput"] {
        background-color: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 24px !important;
        backdrop-filter: blur(12px) !important;
        padding: 4px !important;
    }
    
    div[data-testid="stChatInput"] textarea {
        color: #ffffff !important;
        background-color: transparent !important;
    }

    div[data-testid="stChatInput"]:focus-within {
        border-color: #D8125B !important;
        box-shadow: 0 0 20px rgba(216, 18, 91, 0.4) !important;
        background-color: rgba(255, 255, 255, 0.1) !important;
    }
</style>
""", unsafe_allow_html=True)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Set up Google Gemini AI model
gen_ai.configure(api_key=GOOGLE_API_KEY)
model = gen_ai.GenerativeModel('gemini-2.5-flash')


# Function to translate roles between Gemini-Pro and Streamlit terminology
def translate_role_for_streamlit(user_role):
    if user_role == "model":
        return "assistant"
    else:
        return user_role


# Initialize chat session in Streamlit if not already present
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])


# Display the chatbot's custom animated header
st.markdown("<div class='gradient-header'>Gemini Pro</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Experience the power of Google's advanced AI model</div>", unsafe_allow_html=True)

# Display the chat history
for message in st.session_state.chat_session.history:
    with st.chat_message(translate_role_for_streamlit(message.role)):
        st.markdown(message.parts[0].text)

# Input field for user's message
user_prompt = st.chat_input("Ask Gemini-Pro...")
if user_prompt:
    # Add user's message to chat and display it
    st.chat_message("user").markdown(user_prompt)

    # Send user's message to Gemini-Pro and get the response
    gemini_response = st.session_state.chat_session.send_message(user_prompt)

    # Display Gemini-Pro's response
    with st.chat_message("assistant"):
        st.markdown(gemini_response.text)
