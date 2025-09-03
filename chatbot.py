import streamlit as st
import google.generativeai as genai
from streamlit_chat import message

st.markdown(""" 
    <style>
    .stApp {
        background: #ffe6f0;
    }
    </style>
""", unsafe_allow_html=True)

# Configure Gemini with API key
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

# Load the Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

st.title("KadoshAI University Chatbot 🤖")
st.subheader("Your friendly uni assistant!")
st.divider()

# FAQ section using popover
popover = st.popover("FAQs")
library = popover.checkbox("Where is the library?")
exams = popover.checkbox("How do i register for exams?")
cafe = popover.checkbox("What are the cafeteria hours?")
lecturer = popover.checkbox("How can i contact my lecturer?")
portal = popover.checkbox("How do i reset my portal password?")

if library is True:
    st.write("📚 The library is located at Block L.")
if exams is True:
    st.write("📝 You can register for exams through the Student Portal under the 'Exams' tab.")
if cafe is True:
    st.write("🍔 The cafeteria is open from 8:00 AM to 8:00 PM daily.")
if lecturer is True:
    st.write("📧 You can contact your lecturer via university email or during consultation hours.")
if portal is True:
    st.write("🔑 You can reset your portal password at the IT Helpdesk or online through the 'Forgot Password' link.")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# read through messages that stored in session state
for m in st.session_state.messages:
    if m["role"] == "user":
        message(m["content"], is_user=True)    # if user, display user message on right
    else:
        message(m["content"], is_user=False)

# Accept user input
if prompt := st.chat_input("More questions? Ask here!"):
    if prompt.strip():  # ensures that if the user just presses Enter without typing anything, the chatbot ignores it.
    # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        message(prompt, is_user=True) # display user message on right

# Generate Gemini response
    with st.spinner("Answering..."):
        try:
            response = model.generate_content(prompt) # sends the user’s input (prompt) to Google Gemini
            reply = response.text

            if reply:  # check if reply is not None
                st.session_state.messages.append({"role": "assistant", "content": reply}) # adds the reply to chat history (role: assistant).
                message(reply, is_user=False) # display Gemini response on left

        except Exception as e:      # catch any errors that occur during the API call
            st.error(f"Error: {e}") 

            response = None




