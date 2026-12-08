
import streamlit as st

# ==========================================
# UDAY AI - PREMIUM DARK THEME
# ==========================================

COLORS = {
    "background": "#07111F",
    "sidebar": "#0B1728",
    "card": "#101F33",
    "card_hover": "#142941",
    "primary": "#00BFFF",
    "secondary": "#00E5FF",
    "text": "#F0F7FF",
    "muted": "#91A4B7",
    "border": "#1D3852",
    "success": "#00D68F",
    "danger": "#FF5370",
}

def apply_theme():

    st.markdown(
        f"""
        <style>

        /* MAIN APPLICATION */

        .stApp {{
            background: {COLORS['background']};
            color: {COLORS['text']};
        }}

        [data-testid="stHeader"] {{
            background: transparent;
        }}

        /* SIDEBAR */

        [data-testid="stSidebar"] {{
            background: {COLORS['sidebar']};
            border-right: 1px solid {COLORS['border']};
        }}

        [data-testid="stSidebar"] * {{
            color: {COLORS['text']};
        }}

        /* MAIN CONTENT */

        .block-container {{
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1500px;
        }}

        /* HEADINGS */

        h1, h2, h3 {{
            color: {COLORS['text']} !important;
            font-weight: 700 !important;
        }}

        /* KPI CARDS */

        .uday-card {{
            background: linear-gradient(
                135deg,
                {COLORS['card']},
                #102B42
            );
            border: 1px solid {COLORS['border']};
            border-radius: 16px;
            padding: 22px;
            margin-bottom: 12px;
            transition: all 0.3s ease;
        }}

        .uday-card:hover {{
            border-color: {COLORS['primary']};
            box-shadow: 0 0 18px rgba(0,191,255,0.15);
            transform: translateY(-3px);
        }}

        .uday-label {{
            color: {COLORS['muted']};
            font-size: 13px;
            font-weight: 500;
        }}

        .uday-value {{
            color: {COLORS['text']};
            font-size: 28px;
            font-weight: 700;
            margin-top: 8px;
        }}

        /* BUTTONS */

        .stButton > button {{
            background: linear-gradient(
                90deg,
                {COLORS['primary']},
                {COLORS['secondary']}
            );
            color: #06111E;
            border: none;
            border-radius: 9px;
            font-weight: 700;
            padding: 8px 20px;
            transition: 0.3s ease;
        }}

        .stButton > button:hover {{
            box-shadow: 0 0 15px rgba(0,191,255,0.4);
            border: none;
        }}

        /* INPUTS */

        .stTextInput input,
        .stTextArea textarea,
        .stSelectbox div[data-baseweb="select"] {{
            background: {COLORS['card']};
            color: {COLORS['text']};
            border-color: {COLORS['border']};
        }}

        /* DATAFRAME */

        [data-testid="stDataFrame"] {{
            border: 1px solid {COLORS['border']};
            border-radius: 12px;
            overflow: hidden;
        }}

        /* DIVIDER */

        hr {{
            border-color: {COLORS['border']};
        }}

        /* CUSTOM BRAND */

        .uday-brand {{
            font-size: 27px;
            font-weight: 800;
            letter-spacing: 1px;
            background: linear-gradient(
                90deg,
                #00BFFF,
                #00E5FF
            );
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .uday-subtitle {{
            color: {COLORS['muted']};
            font-size: 12px;
            letter-spacing: 1px;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )


def render_kpi_card(title, value, subtitle=""):

    st.markdown(
        f"""
        <div class="uday-card">
            <div class="uday-label">{title}</div>
            <div class="uday-value">{value}</div>
            <div class="uday-label">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_brand():

    st.markdown(
        """
        <div class="uday-brand">UDAY AI</div>
        <div class="uday-subtitle">
            AI POWERED DATA ANALYST AGENT
        </div>
        """,
        unsafe_allow_html=True
    )
