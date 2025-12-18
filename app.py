import os
import base64
import streamlit as st
import google.generativeai as genai
from PIL import Image
from google.api_core.exceptions import ResourceExhausted

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="AI Image Analyzer with Gemini",
    page_icon="🧠",
    layout="wide"
)

# ------------------ BACKGROUND IMAGE (BASE64) ------------------
def set_background(image_file):
    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# ✅ SET BACKGROUND (bg.jpg must exist)
set_background("bg.jpg")

# ------------------ CUSTOM CSS ------------------
st.markdown("""
<style>

/* Glass card */
.card {
    background: rgba(15, 23, 42, 0.75);
    backdrop-filter: blur(12px);
    padding: 24px;
    border-radius: 18px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.4);
    margin-bottom: 20px;
    color: white;
}

/* Remove unwanted empty blocks */
[data-testid="stHorizontalBlock"] > div:empty {
    display: none;
}

.block-container {
    padding-top: 1.5rem !important;
}

/* Subtitle */
.subtitle {
    color: #cbd5f5;
    font-size: 17px;
}

/* Button */
.stButton>button {
    background: linear-gradient(135deg, #6366f1, #22d3ee);
    color: white;
    border-radius: 14px;
    padding: 10px 24px;
    font-size: 16px;
    border: none;
}
.stButton>button:hover {
    opacity: 0.9;
}

/* Textarea */
textarea {
    font-size: 15px !important;
    border-radius: 12px !important;
}

/* Image */
img {
    border-radius: 14px;
    border: 1px solid rgba(255,255,255,0.15);
}

/* Footer */
.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 13px;
    margin-top: 30px;
}

</style>

""", unsafe_allow_html=True)

# ------------------ HEADER ------------------
st.title("AI Image Analyzer with Gemini")
st.markdown(
    "<div class='subtitle'>Multimodal Image & Text Understanding using Google Gemini</div>",
    unsafe_allow_html=True
)

# ------------------ API KEY ------------------
# ⚠️ Replace with your key OR set via environment variable
os.environ["GOOGLE_API_KEY"] = "API_KEY_HERE"
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

# ------------------ MODEL ------------------
model = genai.GenerativeModel(
    "models/gemini-2.5-flash-preview-09-2025"
)

# ------------------ BACKEND FUNCTION ------------------
def get_gemini_response(prompt, image=None):
    try:
        if image:
            return model.generate_content([prompt, image]).text
        else:
            return model.generate_content(prompt).text

    except ResourceExhausted:
        return "⚠️ API quota exceeded. Please wait and try again."

    except Exception as e:
        return f"❌ Error: {str(e)}"

# ------------------ LAYOUT ------------------
col1, col2 = st.columns([1, 1.3])

# ------------------ LEFT: USER INPUT ------------------
with col1:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("👤 User Input")

    user_prompt = st.text_area(
        "Enter your prompt",
        placeholder="Describe the image / Explain this / What is happening here?",
        height=140
    )

    uploaded_image = st.file_uploader(
        "📤 Upload an image (optional)",
        type=["jpg", "jpeg", "png"]
    )

    image = None
    if uploaded_image:
        image = Image.open(uploaded_image)
        st.markdown("**🖼️ Image Preview**")
        st.image(image, width=400)

    generate_btn = st.button("🧠 Analyze with Gemini")
    st.markdown("</div>", unsafe_allow_html=True)

# ------------------ RIGHT: OUTPUT ------------------
with col2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🤖 Gemini Response")

    if generate_btn:
        if not user_prompt and not image:
            st.warning("Please enter a prompt or upload an image.")
        else:
            with st.spinner("Gemini is thinking... 🤖"):
                result = get_gemini_response(user_prompt, image)

            st.write(result)
    else:
        st.markdown("""
        <div style="
            background: rgba(99,102,241,0.08);
            padding: 18px;
            border-radius: 12px;
            color: #c7d2fe;
        ">
        💡 <b>Try this:</b><br>
        • Upload an image<br>
        • Ask: <i>What is happening here?</i><br>
        • Or: <i>Explain this image</i>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ------------------ FOOTER ------------------
st.markdown(
    "<div class='footer'>Built with ❤️ using Streamlit & Google Gemini</div>",
    unsafe_allow_html=True
)
