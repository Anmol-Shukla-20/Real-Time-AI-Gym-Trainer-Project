import streamlit as st

st.set_page_config(page_title="AI Real-time Gym Coach")

st.title("AI Real time GYM Coach")
st.write("Setup Done!")

def main():
    st.set_page_config(
        page_icon="🏋️‍♂️",
        page_title='AI Enabled Real Time Gym Coach',
        initial_sidebar_state="expanded",
        layout="centered"
    )

    if not render_login_wall():
        return

    initial_session_defaults()

    workout_started = st.session_state.get("workout_started",False)

    with st.sidebar:
        st.title("🏋️‍♂️ Apka AI Coach")

        if st.session_state.username:
            st.caption(f"👤 Logged in {st.session_state.username}")

        st.divider()
