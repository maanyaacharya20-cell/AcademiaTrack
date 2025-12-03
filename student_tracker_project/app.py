# app.py
import streamlit as st
from database import create_tables, verify_user
import pages_router as router

# Init DB and default admin
create_tables()

st.set_page_config(page_title="AcademiaTrack- Login", layout="centered")
st.title("📝AcademiaTrack- Login")
bg_url = "https://i.pinimg.com/736x/d3/96/c0/d396c0a35e1305d3ec80b30161168bbf.jpg"
st.markdown(f"""
<style>
.stApp {{
  background-image: url("{bg_url}");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}}
</style>
""", unsafe_allow_html=True)

if "user" not in st.session_state:
    st.session_state.user = None

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    user = verify_user(username.strip(), password.strip())
    if user:
        # user: (id, username, password, role, student_id)
        st.session_state.user = {
            "id": user[0],
            "username": user[1],
            "role": user[3],
            "student_id": user[4]
        }
        st.success(f"Logged in as {user[1]} ({user[3]})")
        # navigate
        if user[3] == "admin":
            st.switch_page("pages/1_Admin_Dashboard.py")
        else:
            st.switch_page("pages/6_Student_Dashboard.py")
    else:
        st.error("Invalid credentials")

st.markdown("---")
st.info("Student default password is **student123** and register number is the username .")
