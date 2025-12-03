# pages/3_Manage_Students.py
import streamlit as st
from database import get_all_students, get_student_by_id, update_student, delete_student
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

st.title("Manage Students")


students = get_all_students()
if not students:
    st.info("No students yet.")
    st.stop()

cols = st.columns([1,2,2,2,2,1])
cols[0].write("ID")
cols[1].write("Name")
cols[2].write("Email")
cols[3].write("Phone")
cols[4].write("Roll No")
cols[5].write("Actions")

for s in students:
    id_, name, email, phone, roll = s
    c0, c1, c2, c3, c4, c5 = st.columns([1,2,2,2,2,1])
    c0.write(id_)
    c1.write(name)
    c2.write(email)
    c3.write(phone)
    c4.write(roll)
    if c5.button("Edit", key=f"edit_{id_}"):
        st.session_state["_edit_id"] = id_
    
    if c5.button("Delete", key=f"del_{id_}"):
        delete_student(id_)
        st.success("Deleted")
        st.rerun()

# Edit form
if st.session_state.get("_edit_id"):
    sid = st.session_state["_edit_id"]
    row = get_student_by_id(sid)
    if row:
        st.markdown("---")
        st.subheader(f"Edit Student ID {sid}")
        name = st.text_input("Name", row[1])
        email = st.text_input("Email", row[2])
        phone = st.text_input("Phone", row[3])
        roll = st.text_input("Roll No", row[4])
        if st.button("Save Changes"):
            update_student(sid, name, email, phone, roll)
            st.success("Updated")
            del st.session_state["_edit_id"]
            st.rerun()
    else:
        st.error("Student not found")
