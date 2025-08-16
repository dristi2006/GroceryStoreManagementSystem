import streamlit as st
import bcrypt


hashed_password = bcrypt.hashpw("Dristi@28".encode('utf-8'), bcrypt.gensalt())

def admin_login():
    st.sidebar.title("Admin Login")
    
    username = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type="password")
    
    if st.sidebar.button("Login"):
        if username == "dristi":
          
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                st.session_state['logged_in'] = True
                st.success("Successfully logged in!")
            else:
                st.error("Invalid password.")
        else:
            st.error("Invalid username.")
    
    if st.session_state.get('logged_in'):
        st.sidebar.success("Access granted.")

