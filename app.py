import streamlit as st

def load_css():

    with open(
        "styles/style.css"
    ) as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()
st.set_page_config(
    page_title="SmartLearn AI",
    page_icon="🎓",
    layout="wide"
)

st.set_page_config(
    page_title="SmartLearn AI",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 SmartLearn AI")

st.markdown("""

AI-Powered Learning Analytics and Student Support Platform

Helping educators identify student needs, deliver
personalized support, and improve learning outcomes.

What SmartLearn AI Can Do

✅ Predict student performance and risk levels
✅ Identify learners requiring additional support
✅ Group learners using behavioural analytics
✅ Generate personalized learning recommendations
✅ Produce AI-powered educator insight reports


Use the pages on the left navigation panel to explore the system.

Developed by Collins Aboagye Addai :DATA SCIENCE, ML & AI ENGINEER
""")

st.success("System Ready")