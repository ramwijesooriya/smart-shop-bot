import streamlit as st
import requests
import os


# 1. Configuration
BACKEND_HOST = os.getenv("BACKEND_URL", "http://localhost:8000")
API_URL = f"{BACKEND_HOST}/api/v1/ask"
API_KEY = "test-key"

# 2. Page Setup
st.set_page_config(page_title="Smart Shop AI", page_icon="🛍️")
st.title("🛍️ Smart Shop Assistant")
st.markdown("Ask about our products (Inventory) or store rules (Policy).")

# 3. Chat History (State)
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 4. User Input
if prompt := st.chat_input("How can I help you today?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 5. Call the Backend API
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Send data to your FastAPI backend
                payload = {"question": prompt, "shop_id": "shop_01"}
                headers = {"X-API-Key": API_KEY}
                
                response = requests.post(API_URL, json=payload, headers=headers)
                
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer found.")
                else:
                    answer = f"Error: {response.text}"
            
            except Exception as e:
                answer = f"Connection Error: Is the backend running? ({e})"
            
            st.markdown(answer)
    
    # Add AI response to history
    st.session_state.messages.append({"role": "assistant", "content": answer})