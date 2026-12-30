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

    with open(font_path, "rb") as f:
        encoded  = base64.b64encode(f.read()).decode()   # Converting Small Images to Text Format... 

        ext = os.path.splitext(font_path)[1].lstrip(".")    # Extension..
        fmt = {"otf": "opentype"}.get(ext, ext)   # Format..
        mime = {"otf": "font/otf"}.get(ext, f"font/{ext}")   # MIME Type(text, image, video etc).... OTF = Open Type Format..
        
        st.markdown(f"""
            <style>
            @font-face {{
                font-family: '{font_names}';
                src: url('data: {mime}; base64: {encoded}') format({'fmt'});
                font-weight: 100 900;
                font-style: normal;
            }}
            </style>
        """,unsafe_allow_html=True)
