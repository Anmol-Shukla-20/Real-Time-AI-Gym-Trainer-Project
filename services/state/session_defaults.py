import streamlit as st

def initial_session_defaults():
    defaults= {
        "reps":0,
        "target_sets":0,
        "reps_per_set":0,
        "sets_completed":0,
        "current_set_reps":0,
        "workout_complete":False,
        "last_notified_sets_completed":0,
        "last_notified_workout_complete":0,
        "set_cycle_started_at":0.0,
        "last_exercise_type":"Squats",

        # Workout Plan (Set before starting)
        "workout_started":False,
        "plan_exercise":"Squats",
        "plan_sets":3,
        "plan_reps":10,
    }
