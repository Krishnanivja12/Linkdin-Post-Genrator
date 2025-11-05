import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post

# =========================
# App Configuration
# =========================
st.set_page_config(
    page_title="LinkedIn Post Generator",
    page_icon="💡",
    layout="centered"
)

# --- Refined Light-Themed CSS ---
st.markdown("""
    <style>
        /* General layout */
        .main {
            background-color: #fafafa;
            color: #1c1c1c;
            font-family: "Inter", sans-serif;
        }

        /* Title */
        h1 {
            color: #222831;
            text-align: center;
            margin-bottom: 0.3em;
        }

        /* Sub captions */
        .stCaption, .stMarkdown p {
            color: #555 !important;
        }

        /* Buttons */
        .stButton > button {
            background-color: #00adb5 !important;
            color: white !important;
            border-radius: 10px !important;
            font-weight: 600 !important;
            border: none !important;
            transition: 0.3s;
        }

        .stButton > button:hover {
            background-color: #028f96 !important;
            transform: scale(1.02);
        }

        /* Divider */
        hr {
            border: none;
            height: 1px;
            background-color: #e0e0e0;
            margin: 1.5em 0;
        }

        /* Generated Post Section (Light-Themed Card) */
        .generated-post {
            background: linear-gradient(180deg, #222831 100%, #f7fafa 0%);
            color:   rgb (250, 250, 250);
            padding: 1.2em 1.4em;
            border-radius: 12px;
            box-shadow: 0px 2px 8px rgba(0, 0, 0, 0.08);
            border-left: 5px solid #00adb5;
            max-height: 350px;
            overflow-y: auto;
            white-space: pre-wrap;
            font-family: "Inter", sans-serif;
            font-size: 0.95rem;
            line-height: 1.6;
        }

        /* Copy button alignment */
        .copy-btn {
            display: flex;
            justify-content: flex-end;
            margin-top: 0.4em;
        }

        .copy-btn button {
            background-color: #00adb5 !important;
            color: #ffffff !important;
            border-radius: 8px !important;
            border: none !important;
            font-size: 0.85rem !important;
            font-weight: 500 !important;
            transition: 0.2s;
        }

        .copy-btn button:hover {
            background-color: #028f96 !important;
        }

        /* Footer */
        footer {
            text-align: center;
            font-size: 0.9rem;
            color: #666;
            margin-top: 2.5em;
            padding-top: 1em;
            border-top: 1px solid #e0e0e0;
        }
    </style>
""", unsafe_allow_html=True)


# =========================
# Cache Few-Shot Model
# =========================
@st.cache_resource
def load_few_shot_model():
    """Load and cache FewShotPosts for performance."""
    return FewShotPosts()


# =========================
# Constants
# =========================
LENGTH_OPTIONS = ["Short", "Medium", "Long"]
LANGUAGE_OPTIONS = ["English", "Hinglish"]


# =========================
# Main App
# =========================
def main():
    st.title("💡 LinkedIn Post Generator")
    st.caption("Effortlessly craft professional LinkedIn posts using AI 🤖")

    # Load model
    fs = load_few_shot_model()
    tags = fs.get_tags()

    # --- Customization Panel ---
    st.markdown("###  Customize Your Post")
    col1, col2, col3 = st.columns(3)

    with col1:
        selected_tag = st.selectbox("**Topic**", options=tags)
    with col2:
        selected_length = st.selectbox("**Length**", options=LENGTH_OPTIONS)
    with col3:
        selected_language = st.selectbox("**Language**", options=LANGUAGE_OPTIONS)

    st.markdown("<hr>", unsafe_allow_html=True)

    # --- Generate Post Button ---
    if st.button("🚀 Generate Post", use_container_width=True):
        with st.spinner("Crafting your LinkedIn post... please wait ⏳"):
            try:
                post = generate_post(selected_length, selected_language, selected_tag)
                st.success("✅ Post generated successfully!")
                st.markdown("### ✍️ Your Generated Post:")

                # Display light-themed post box
                st.markdown(f"<div class='generated-post' id='post-box'>{post}</div>", unsafe_allow_html=True)

            except Exception as e:
                st.error(f"⚠️ An error occurred: {e}")

    # --- Footer ---
    st.markdown("""
        <footer>
            💡 Built by <b>Krishna</b> | Powered by <b>AI 🚀</b>
        </footer>
    """, unsafe_allow_html=True)


# =========================
# Entry Point
# =========================
if __name__ == "__main__":
    main()
