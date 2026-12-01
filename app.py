import streamlit as st
import os
from datetime import datetime
from ai import analyze_charts
from pathlib import Path
import base64
from api import get_api_key, save_api_key

st.set_page_config(page_title="Trader Bot", layout="wide")

api_key = get_api_key()

if not api_key:
    st.title("🔑 ورود به برنامه")
    st.warning("جهت استفاده از برنامه لطفاً API Key خود را وارد کنید.")
    
    user_key = st.text_input("OpenAI / GapGPT API Key:", type="password")
    
    if st.button("ذخیره و ورود"):
        if user_key.strip():
            save_api_key(user_key)
            st.success("کلید ذخیره شد! در حال انتقال...")
            st.rerun()
        else:
            st.error("لطفاً یک کلید معتبر وارد کنید.")
    st.stop()

# Functions

def load_font(font_path):
    font_path = Path(font_path)
    with open(font_path, "rb") as f:
        return base64.b64encode(f.read()).decode()
    
# Fonts

font_regular = load_font("fonts/Vazir.ttf")

# Load fonts

st.markdown(f"""
    <style>
            
        @font-face{{
            font-family: 'Vazir';
            src: url(data:font/ttf;base64,{font_regular}) format('truetype');
            font-weight: 400;
        }}

        .st-emotion-cache-1w723zb{{
            width: 100%;
            padding: 6rem 1rem 10rem;
            max-width: 736px;
            direction: rtl;
        }}

        .st-emotion-cache-6urfhe {{
            font-family: "Source Sans", Vazir, sans-serif;
            font-size: 0.875rem;
            color: inherit;
            max-width: 100%;
            overflow-wrap: break-word;
        }}

        p, ol, ul, dl{{
            margin: 0px 0px 1rem;
            padding: 0px;
            padding-left: 5px;
            padding-right: 5px;
            font-size: 13px;
            font-weight: 400;
            font-family: Vazir;
        }}

        #:r2:{{
            font-family: Vazir;
        }}

        *{{
            font-family: 'Vazir', sans-serif
            font-size: 14px;
        }}

        span{{
            font-family: Vazir;
        }}

        .st-emotion-cache-3pwa5w{{
            width: 100%;
            height: auto;
            text-align: left;
            max-width: 100%;
            min-width: 1rem;
            position: relative;
            overflow: visible;
            direction: rtl;
            text-align: right;
        }}
        
    </style>
""", unsafe_allow_html=True)

# Variables

upload_folder = "uploadCharts"
lower_tf_folder = os.path.join(upload_folder, "lowerTimeframe")
medium_tf_folder = os.path.join(upload_folder, "mediumTimeframe")
higher_tf_folder = os.path.join(upload_folder, "higherTimeframe")

# Make directoris

os.makedirs(lower_tf_folder, exist_ok=True)
os.makedirs(medium_tf_folder, exist_ok=True)
os.makedirs(higher_tf_folder, exist_ok=True)

# UI

st.set_page_config(page_title="Enigma", layout="centered")

lower_tf_file = st.file_uploader(
    "اسکرین شات تایم فریم پایین",
    type=["png", "jpg", "jpeg"],
    help="Import your lower time frame 1Minutes / 5Minutes screenshot"
)

medium_tf_file = st.file_uploader(
    "اسکرین شات تایم فریم 30 دقیقه",
    type=["png", "jpg", "jpeg"],
    help="Import your higher time frame 30Min screenshot"
)

higher_tf_file = st.file_uploader(
    "اسکرین شات تایم فریم بالا",
    type=["png", "jpg", "jpeg"],
    help="Import your higher time frame 4Hour / 1Day screenshot"
)

if st.button("ذخیره و ارسال برای بررسی"):
    if lower_tf_file and higher_tf_file and medium_tf_file:
        try:
            session_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

            lower_tf_path = os.path.join(lower_tf_folder, f"{session_id}_lower.png")
            with open(lower_tf_path, "wb") as f:
                f.write(lower_tf_file.getbuffer())

            medium_tf_path = os.path.join(medium_tf_folder, f"{session_id}_medium.png")
            with open(medium_tf_path, "wb") as f:
                f.write(medium_tf_file.getbuffer())

            higher_tf_path = os.path.join(higher_tf_folder, f"{session_id}_higher.png")
            with open(higher_tf_path, "wb") as f:
                f.write(higher_tf_file.getbuffer())

            st.success(f"با موفقیت ذخیره شد!")

            st.info("در حال ارسال به هوش مصنوعی...")
            result = analyze_charts(lower_tf_path, medium_tf_path, higher_tf_path)
            st.success("✅ بررسی با موفقیت پایان یافت!")
            st.subheader("خروجی مدل")
            st.json(result)
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("⚠️ لطفا هر سه تصویر را آپلود کنید.")