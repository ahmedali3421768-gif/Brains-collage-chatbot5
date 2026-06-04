import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
from prompt import SYSTEM_PROMPT
from google_sheet import save_lead

# =====================================================
# LOAD ENVIRONMENT VARIABLES
# =====================================================

load_dotenv()

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Educational AI Assistant",
    page_icon="🎓",
    layout="wide"
)

# =====================================================
# LOAD CSS
# =====================================================

def load_css():
    try:
        with open("style.css", "r", encoding="utf-8") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )
    except FileNotFoundError:
        st.warning("style.css file not found")

load_css()

# =====================================================
# GROQ CLIENT
# =====================================================

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# =====================================================
# SESSION MEMORY
# =====================================================

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

# =====================================================
# HEADER
# =====================================================

st.markdown(
    """
    <h1 style='text-align:center;'>
        🎓 Educational AI Assistant
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style='text-align:center; color:gray;'>
        Ask about admissions, courses, fees, schedules, campuses, and more.
    </p>
    """,
    unsafe_allow_html=True
)

# =====================================================
# DISPLAY CHAT HISTORY
# =====================================================

for message in st.session_state.messages:

    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# =====================================================
# USER INPUT
# =====================================================

user_input = st.chat_input(
    "Ask a question..."
)

# =====================================================
# SEND MESSAGE
# =====================================================

if user_input:

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Assistant placeholder
    with st.chat_message("assistant"):

        message_placeholder = st.empty()

        try:

            with st.spinner("Thinking..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=st.session_state.messages,
                    temperature=0.7,
                    max_tokens=1024
                )

                bot_reply = response.choices[0].message.content

                message_placeholder.markdown(bot_reply)

        except Exception as e:

            bot_reply = f"Error: {str(e)}"

            message_placeholder.error(bot_reply)

    # Save assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": bot_reply
        }
    )

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.title("🎓 Information")

    st.markdown("---")

    st.markdown("""
    ### Quick Topics

    - Admissions
    - Courses
    - Fees
    - Timings
    - Scholarships
    - Campuses
    - Contact Information
    """)

    st.markdown("---")

st.subheader("📋 Contact Request")

with st.form("lead_form"):

    lead_name = st.text_input("Full Name")
    lead_phone = st.text_input("Phone Number")

    submit_lead = st.form_submit_button("Submit")

    if submit_lead:

        if lead_name and lead_phone:

            try:
                save_lead(
                    lead_name,
                    lead_phone
                )

                st.success(
                    "✅ Thank you! Our team will contact you soon."
                )

            except Exception as e:

                st.error(
                    f"Failed to save data: {e}"
                )

        else:

            st.warning(
                "Please fill all fields."
            )


    st.markdown("---")

    st.caption("BRAINS COLLAGE AI ASSISTANT")