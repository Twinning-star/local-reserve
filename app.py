import streamlit as st
import streamlit.components.v1 as components
import os

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Locale — Hyper-Local Concierge",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Hide Streamlit chrome for a clean full-page feel ───────────────────────────
st.markdown("""
<style>
    #MainMenu, header, footer { visibility: hidden; }
    .block-container { padding: 0 !important; max-width: 100% !important; }
    [data-testid="stAppViewContainer"] { padding: 0; }
    [data-testid="stVerticalBlock"] { gap: 0; padding: 0; }
</style>
""", unsafe_allow_html=True)

# ── Load the HTML app ──────────────────────────────────────────────────────────
html_path = os.path.join(os.path.dirname(__file__), "index.html")

with open(html_path, "r", encoding="utf-8") as f:
    html_content = f.read()

# ── Inject the Anthropic API key from Streamlit secrets (optional) ─────────────
# To enable AI concierge: add ANTHROPIC_API_KEY to your Streamlit Cloud secrets
# See: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management
api_key = ""
try:
    api_key = st.secrets["ANTHROPIC_API_KEY"]
except (KeyError, FileNotFoundError):
    pass  # AI concierge will show a friendly message if no key is set

if api_key:
    html_content = html_content.replace(
        'window.ANTHROPIC_API_KEY || ""',
        f'"{api_key}"'
    )

# ── Render the full app ────────────────────────────────────────────────────────
components.html(html_content, height=900, scrolling=True)
