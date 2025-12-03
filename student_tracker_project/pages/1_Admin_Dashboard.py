# pages/1_Admin_Dashboard.py
import streamlit as st
from database import get_all_students
from pages_router import current_page

# ensure user is admin
user = st.session_state.get("user")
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
if not user or user.get("role") != "admin":
    st.error("Unauthorized. Login as admin.")
    st.stop()

st.set_page_config(page_title="Admin Dashboard")
st.title("🛠 Admin Dashboard")
# show quick stats
students = get_all_students()
st.subheader(f"Total students: {len(students)}")
