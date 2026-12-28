import os
import streamlit as st
import base64

def load_css(file_path):    # Reading/Loading style.css
    if os.path.exists(file_path):
        with open(file_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def inject_local_font(font_path,font_names):
    if not os.path.exists(font_path):
        return
