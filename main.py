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
       
        st.subheader("Workout Plan")

        if not workout_started:
            st.selectbox("Exercise",options=EXERCISE_OPTIONS,key="plan_exercise",placeholder="Choose an Exercise to Start!")

            st.number_input("sets",min_values=0,max_values=50,key="plan_sets",step=1)
            
            st.markdown("")  # empty space...

            start_session_button = st.button("Start session",width="stretch",key="start_session_button")

            if start_session_button:
                st.session_state["workout_started"] = True
                st.rerun()
        else:
            exercise= st.session_state.get("plan_exercise")

            sets = st.session_state.get("plan_sets")

            reps = st.session_state.get("plan_reps")
