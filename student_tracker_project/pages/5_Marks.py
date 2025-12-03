# pages/5_Marks.py
import streamlit as st
from database import get_all_students, add_mark, get_marks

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

st.title("📝 Marks")


students = get_all_students()
if not students:
    st.info("No students available.")
    st.stop()

sid = st.selectbox("Select student", options=[(s[0], f"{s[1]} ({s[4]})") for s in students], format_func=lambda x: x[1])
subject = st.text_input("Subject")
score = st.number_input("Score", min_value=0, max_value=100, value=0)

if st.button("Add Mark"):
    if not subject:
        st.error("Enter subject")
    else:
        add_mark(sid[0], subject, int(score))
        st.success("Mark added")

st.markdown("---")
st.subheader("View Marks for a student")
student_choice = st.selectbox("Choose student to view", options=[(s[0], f"{s[1]} ({s[4]})") for s in students], key="view_marks")
if st.button("Show Marks"):
    recs = get_marks(student_choice[0])
    if not recs:
        st.info("No marks.")
    else:
        for subj, sc in recs:
            st.write(f"{subj}: {sc}")
