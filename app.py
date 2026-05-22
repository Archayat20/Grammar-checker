import streamlit as st
from grammar_checker import GrammarChecker

GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
GROQ_MODEL = st.secrets.get("GROQ_MODEL", "llama-3.3-70b-versatile")
from UI import render_inputs, render_check_button, render_results

# Page Config
st.set_page_config(page_title="Grammar Checker", page_icon="✍️")
st.title("✍️ Grammar Checker")
st.write("Check your grammar and get a polished rewrite — powered by Groq.")


tone, user_text = render_inputs()


check = render_check_button()

# Run Check
if check:
    if not user_text.strip():
        st.warning("Please enter some text first.")
        st.stop()

    with st.spinner("Checking your grammar..."):
        try:
            checker = GrammarChecker(api_key=GROQ_API_KEY, model=GROQ_MODEL)
            st.session_state["result"] = checker.check(text=user_text, tone=tone)
            st.session_state["tone"] = tone
        except Exception as e:
            st.error(f"Something went wrong: {str(e)}")

# shows results
if "result" in st.session_state:
    render_results(st.session_state["result"], st.session_state["tone"])