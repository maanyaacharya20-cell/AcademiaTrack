# pages/2_Add_Student.py
import streamlit as st
from database import add_student, get_all_students
from pages_router import current_page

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
    st.error("Unauthorized.")
    st.stop()

st.title("➕ Add Student")


with st.form("add_student_form", clear_on_submit=True):
    name = st.text_input("Full Name", "")
    email = st.text_input("Email")
    phone = st.text_input("Phone")
    roll_no = st.text_input("Roll No / Username (unique)")
    username = st.text_input("Login Username (optional; default = roll_no)")
    password = st.text_input("Login Password (optional; default = student123)")
    submitted = st.form_submit_button("Add Student")

if submitted:
    if not name or not roll_no:
        st.error("Please provide at least name and roll_no.")
    else:
        sid = add_student(name, email, phone, roll_no, username=username or None, password=password or None)
        st.success(f"Student added with id {sid}. Login username: {username or roll_no}, password: {password or 'student123'}")

st.markdown("---")
st.subheader("Existing Students")
for s in get_all_students():
    st.write(f"ID: {s[0]}  |  Name: {s[1]}  |  Email: {s[2]}  |  Phone: {s[3]}  |  Roll: {s[4]}")
