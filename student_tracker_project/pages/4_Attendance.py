# pages/4_Attendance.py
import streamlit as st
from database import get_all_students, add_attendance, get_attendance
from datetime import datetime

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

st.title("🗓 Attendance")


students = get_all_students()
if not students:
    st.info("No students available.")
    st.stop()

sid = st.selectbox("Select student", options=[(s[0], f"{s[1]} ({s[4]})") for s in students], format_func=lambda x: x[1])
date = st.date_input("Date", datetime.today())
status = st.selectbox("Status", ["Present", "Absent", "Leave"])

if st.button("Mark Attendance"):
    add_attendance(sid[0], date.isoformat(), status)
    st.success("Attendance recorded")

st.markdown("---")
st.subheader("View Attendance for a student")
student_choice = st.selectbox("Choose student to view", options=[(s[0], f"{s[1]} ({s[4]})") for s in students], key="view_att")
if st.button("Show Attendance"):
    recs = get_attendance(student_choice[0])
    if not recs:
        st.info("No attendance records.")
    else:
        for d, stt in recs:
            st.write(f"{d} — {stt}")
