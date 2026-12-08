
import streamlit as st

def render_sidebar():

    st.sidebar.title("🚀 UDAY AI")
    st.sidebar.caption("Intelligent Data Analyst Agent")

    st.sidebar.divider()

    active_page = st.sidebar.radio(
        "MAIN MENU",
        [
            "Home",
            "Data Cleaning",
            "Customer Requirement",
            "Formula Engine",
            "Business Analysis",
            "Data Analysis",
            "Visualization Dashboard",
            "PDF Report"
        ],
        key="active_page"
    )

    return active_page
