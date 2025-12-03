# pages_router.py
import streamlit as st

def go_to(page_name: str):
    # set query param so pages can read
    st.experimental_set_query_params(page=page_name)
    st.rerun()

def current_page():
    params = st.query_params()
    return params.get("page", [None])[0]
