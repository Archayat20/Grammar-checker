import streamlit as st


def render_inputs():
    """Returns user inputs."""

    st.header("Step 1: Choose Settings")
    tone = st.selectbox("Target tone", ["Formal", "Casual", "Academic", "Business"])

    st.header("Step 2: Paste Your Text")
    user_text = st.text_area("Your text", height=200, placeholder="Type or paste your text here...")

    return tone, user_text


def render_check_button() :
    st.header("Step 3: Check Grammar")
    return st.button("✅ Check Grammar", type="primary")


def render_score(result):
    score = result.get("score", 0)
    st.metric("Writing Score", f"{score} / 100")
    st.write(f"**Feedback:** {result.get('summary', '')}")


def render_errors(result):
    st.subheader("🔍 Errors Found")
    errors = result.get("errors", [])

    if not errors:
        st.success("No errors found! Your writing looks great.")
        return

    st.write(f"Found **{len(errors)} issue(s)**:")
    for i, err in enumerate(errors, 1):
        with st.expander(f"Issue {i}: {err.get('original', '')}"):
            st.write(f"❌ **Wrong:** {err.get('original', '')}")
            st.write(f"✅ **Correct:** {err.get('corrected', '')}")
            st.write(f"💡 **Why:** {err.get('explanation', '')}")


def render_rewrite(result, tone):
    st.subheader(f"✨ Rewritten Text ({tone} tone)")
    rewrite_1 = result.get("rewrite_1", "")
    rewrite_2 = result.get("rewrite_2", "")

    st.write("**Option 1:**")
    st.write(rewrite_1)
    st.write("**Option 2:**")
    st.write(rewrite_2)
    st.download_button(
        label="⬇️ Download Rewrite",
        data=f"Option 1:\n{rewrite_1}\n\nOption 2:\n{rewrite_2}",
        file_name="rewritten_text.txt",
        mime="text/plain"
    )


def render_results(result, tone):
    st.divider()
    st.header("Results")
    render_score(result)
    st.divider()
    render_errors(result)
    st.divider()
    render_rewrite(result, tone)