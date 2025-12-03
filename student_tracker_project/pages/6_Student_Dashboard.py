# pages/6_Student_Dashboard.py
import streamlit as st
from database import get_student_by_id, get_attendance, get_marks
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
if not user or user.get("role") != "student":
    st.error("Unauthorized. Login as student.")
    st.stop()

st.title("🎓 Student Dashboard")

student_id = user.get("student_id")
student = get_student_by_id(student_id)
if not student:
    st.error("Student record missing.")
    st.stop()

st.subheader("Your Details")
st.write(f"**ID:** {student[0]}")
st.write(f"**Name:** {student[1]}")
st.write(f"**Email:** {student[2]}")
st.write(f"**Phone:** {student[3]}")
st.write(f"**Roll No:** {student[4]}")

st.markdown("---")
st.subheader("Attendance")
att = get_attendance(student_id)
if not att:
    st.info("No attendance records.")
else:
    for d, s in att:
        st.write(f"{d} — {s}")

st.markdown("---")
st.subheader("Marks")
marks = get_marks(student_id)
if not marks:
    st.info("No marks yet.")
else:
    for subj, sc in marks:
        st.write(f"{subj}: {sc}")

if st.button("Logout"):
    st.session_state.user = None
    st.experimental_set_query_params()
    st.rerun()
