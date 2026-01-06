import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# -----------------------------
# Page / Theme
# -----------------------------
st.set_page_config(
    page_title="⚽ Football Analysis • 2024-2025",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Premium UI CSS (Charcoal/Graphite Dark Mode + Glassmorphism x Soft Neumorphism + Strong 3D Depth)
st.markdown(
    r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

:root{
  --bg0:#070A10;
  --bg1:#0A0F18;
  --bg2:#0D1320;

  --panelA: rgba(18, 24, 37, 0.72);
  --panelB: rgba(12, 18, 30, 0.58);

  --stroke: rgba(255,255,255,0.085);
  --stroke2: rgba(255,255,255,0.12);

  --text:#e7edf6;
  --muted:#9aa4b2;

  --accent:#00ff87;      /* neon green */
  --accent2:#38bdf8;     /* cyan */
  --accent3:#60a5fa;     /* electric blue */

  /* Depth / Neumorphism-ish stack */
  --shadow-deep:
    0 30px 70px rgba(0,0,0,0.72),
    0 14px 26px rgba(0,0,0,0.52);
  --shadow-float:
    0 20px 55px rgba(0,0,0,0.62),
    0 10px 22px rgba(0,0,0,0.42);
  --inner-hi:
    inset 0 1px 0 rgba(255,255,255,0.05),
    inset 0 -1px 0 rgba(0,0,0,0.25);

  --radius: 16px;
  --radius-sm: 12px;

  --ease: cubic-bezier(0.2, 0.9, 0.2, 1);
}

/* Global Font */
html, body, [class*="css"]{
  font-family: 'Inter', system-ui, -apple-system, Segoe UI, Roboto, sans-serif !important;
  color: var(--text);
}

/* Background */
.main{
  background:
    radial-gradient(900px 560px at 10% 6%, rgba(96,165,250,0.11) 0%, rgba(0,0,0,0) 55%),
    radial-gradient(880px 560px at 92% 10%, rgba(56,189,248,0.08) 0%, rgba(0,0,0,0) 58%),
    radial-gradient(900px 560px at 90% 96%, rgba(0,255,135,0.08) 0%, rgba(0,0,0,0) 55%),
    linear-gradient(180deg, var(--bg0) 0%, var(--bg1) 45%, var(--bg2) 100%);
}

.block-container{
  padding-top: 1.1rem;
  padding-bottom: 2.4rem;
}

h1, h2, h3, h4{
  color: var(--text);
  letter-spacing: -0.02em;
}
.small-muted{ color: var(--muted); font-size: 0.95rem; letter-spacing: 0.2px; }

/* ---------------------------------
   Header / Cards (Glass + Soft Neu)
---------------------------------- */
.glass{
  background: linear-gradient(180deg, rgba(18,24,37,0.78) 0%, rgba(10,15,24,0.58) 100%);
  border: 1px solid var(--stroke);
  border-radius: var(--radius);
  padding: 16px 16px;
  box-shadow: var(--shadow-float), var(--inner-hi);
  position: relative;
  overflow: hidden;
}
.glass::before{
  content:"";
  position:absolute;
  inset:-2px;
  background:
    radial-gradient(900px 220px at 12% 0%, rgba(56,189,248,0.12) 0%, rgba(0,0,0,0) 60%),
    radial-gradient(900px 220px at 88% 14%, rgba(0,255,135,0.10) 0%, rgba(0,0,0,0) 62%);
  pointer-events:none;
}

.kpi{
  background: linear-gradient(180deg, rgba(18,24,37,0.78) 0%, rgba(10,15,24,0.58) 100%);
  border: 1px solid var(--stroke);
  border-radius: var(--radius);
  padding: 14px 14px;
  box-shadow: var(--shadow-float), var(--inner-hi);
  position: relative;
  overflow: hidden;
}
.kpi::after{
  content:"";
  position:absolute;
  inset:0;
  background: linear-gradient(120deg, rgba(255,255,255,0.06) 0%, rgba(255,255,255,0) 35%, rgba(255,255,255,0) 100%);
  opacity: 0.35;
  pointer-events:none;
}
.kpi .label{ color: var(--muted); font-size: 0.82rem; letter-spacing: 0.8px; text-transform: uppercase; }
.kpi .value{ color: var(--text); font-weight: 800; font-size: 1.45rem; line-height: 1.1; }
.kpi .delta{ color: var(--accent); font-weight: 800; font-size: 0.9rem; margin-top: 2px; }

/* Badge */
.badge{
  display:inline-block;
  padding: 6px 10px;
  border-radius: 999px;
  background: rgba(0,255,135,0.10);
  border: 1px solid rgba(0,255,135,0.20);
  color: var(--accent);
  font-weight: 800;
  font-size: 0.84rem;
  letter-spacing: 0.3px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.05);
}

.hr{
  height:1px;
  background: rgba(255,255,255,0.08);
  margin: 10px 0 16px 0;
}

/* ---------------------------------
   PREMIUM SELECTION PANELS (Main)
---------------------------------- */
.select-panel{
  background: linear-gradient(180deg, rgba(18,24,37,0.84) 0%, rgba(10,15,24,0.62) 100%);
  border: 1px solid rgba(255,255,255,0.10);
  border-radius: 18px;
  padding: 16px 16px;
  box-shadow: var(--shadow-deep), var(--inner-hi);
  position: relative;
  overflow: hidden;
  margin-bottom: 14px;
  transform: translateZ(0);
  transition: transform 220ms var(--ease), border 220ms var(--ease), box-shadow 220ms var(--ease);
}

.select-panel::before{
  content:"";
  position:absolute;
  inset:-2px;
  background:
    radial-gradient(700px 220px at 18% 0%, rgba(96,165,250,0.18) 0%, rgba(0,0,0,0) 60%),
    radial-gradient(700px 220px at 88% 10%, rgba(0,255,135,0.15) 0%, rgba(0,0,0,0) 62%);
  pointer-events:none;
  opacity: 0.85;
}

.select-panel::after{
  content:"";
  position:absolute;
  inset:0;
  background:
    linear-gradient(180deg, rgba(255,255,255,0.07) 0%, rgba(255,255,255,0.00) 28%),
    linear-gradient(110deg, rgba(255,255,255,0.06) 0%, rgba(255,255,255,0.00) 42%);
  pointer-events:none;
  opacity: 0.32;
}

.select-panel:hover{
  transform: translateY(-2px);
  border: 1px solid rgba(56,189,248,0.26);
  box-shadow:
    0 36px 85px rgba(0,0,0,0.78),
    0 18px 34px rgba(0,0,0,0.55),
    inset 0 1px 0 rgba(255,255,255,0.06);
}

.select-panel-inner{ position: relative; z-index: 1; }
.select-panel-head{ display:flex; align-items:center; gap: 12px; margin-bottom: 10px; }

.select-panel-ico{
  width: 44px; height: 44px;
  border-radius: 14px;
  display:flex; align-items:center; justify-content:center;
  background: rgba(255,255,255,0.045);
  border: 1px solid rgba(255,255,255,0.09);
  box-shadow: 0 18px 40px rgba(0,0,0,0.52), inset 0 1px 0 rgba(255,255,255,0.05);
  font-size: 1.2rem;
  position: relative;
  overflow:hidden;
}
.select-panel-ico::after{
  content:"";
  position:absolute; inset:-2px;
  background: radial-gradient(20px 20px at 30% 30%, rgba(0,255,135,0.18) 0%, rgba(0,0,0,0) 60%);
  pointer-events:none;
}

.select-panel-title{
  font-weight: 900;
  font-size: 1.05rem;
  color: rgba(231,237,246,0.98);
  letter-spacing: -0.01em;
  line-height: 1.1;
}
.select-panel-sub{
  color: rgba(154,164,178,0.98);
  font-size: 0.92rem;
  margin-top: 2px;
  letter-spacing: 0.2px;
}

/* ---------------------------------
   TYPOGRAPHY for widget labels
---------------------------------- */
section.main div[data-testid="stWidgetLabel"] > label{
  font-size: 1.05rem !important;
  font-weight: 900 !important;
  color: rgba(231,237,246,0.94) !important;
  letter-spacing: 0.2px !important;
}

/* ---------------------------------
   MAIN AREA SELECTBOX / MULTISELECT
   - Floating dropdown
   - Option cards
   - Micro interactions
---------------------------------- */
section.main div[data-testid="stSelectbox"] div[role="combobox"],
section.main div[data-testid="stMultiSelect"] div[role="combobox"]{
  background: linear-gradient(180deg, rgba(20,26,40,0.88) 0%, rgba(12,18,30,0.72) 100%) !important;
  border: 1px solid rgba(255,255,255,0.14) !important;
  border-radius: 16px !important;
  min-height: 62px !important;
  padding: 8px 12px !important;
  box-shadow:
    0 22px 64px rgba(0,0,0,0.62),
    0 10px 22px rgba(0,0,0,0.42),
    inset 0 1px 0 rgba(255,255,255,0.05) !important;
  transition: transform 180ms var(--ease), border 180ms var(--ease), box-shadow 180ms var(--ease), background 180ms var(--ease) !important;
}

section.main div[data-testid="stSelectbox"] div[role="combobox"]:hover,
section.main div[data-testid="stMultiSelect"] div[role="combobox"]:hover{
  border: 1px solid rgba(56,189,248,0.52) !important;
  background: linear-gradient(180deg, rgba(26,34,52,0.92) 0%, rgba(14,20,33,0.76) 100%) !important;
  box-shadow:
    0 0 0 4px rgba(56,189,248,0.10),
    0 26px 80px rgba(0,0,0,0.70),
    0 12px 26px rgba(0,0,0,0.46),
    inset 0 1px 0 rgba(255,255,255,0.06) !important;
  transform: translateY(-1px) scale(1.005) !important;
}

section.main div[data-testid="stSelectbox"] div[role="combobox"]:focus-within,
section.main div[data-testid="stMultiSelect"] div[role="combobox"]:focus-within{
  border: 1px solid rgba(0,255,135,0.62) !important;
  box-shadow:
    0 0 0 4px rgba(0,255,135,0.08),
    0 30px 92px rgba(0,0,0,0.76),
    0 14px 30px rgba(0,0,0,0.50),
    inset 0 1px 0 rgba(255,255,255,0.06) !important;
}

/* Dropdown list panel (floating glass) */
section.main div[data-testid="stSelectbox"] div[role="listbox"],
section.main div[data-testid="stMultiSelect"] div[role="listbox"]{
  background: linear-gradient(180deg, rgba(8,12,20,0.96) 0%, rgba(8,12,20,0.90) 100%) !important;
  border: 1px solid rgba(255,255,255,0.12) !important;
  border-radius: 16px !important;
  box-shadow:
    0 40px 120px rgba(0,0,0,0.82),
    0 16px 34px rgba(0,0,0,0.62),
    inset 0 1px 0 rgba(255,255,255,0.05) !important;
  backdrop-filter: blur(14px) !important;
  padding: 8px !important;
}

/* Option items as subtle elevated cards */
section.main div[role="option"]{
  margin: 6px 6px !important;
  border-radius: 14px !important;
  padding: 12px 12px !important;
  border: 1px solid rgba(255,255,255,0.06) !important;
  background: linear-gradient(180deg, rgba(18,24,37,0.55) 0%, rgba(10,15,24,0.40) 100%) !important;
  box-shadow:
    0 10px 26px rgba(0,0,0,0.38),
    inset 0 1px 0 rgba(255,255,255,0.05) !important;
  transition: transform 170ms var(--ease), box-shadow 170ms var(--ease), border 170ms var(--ease), background 170ms var(--ease) !important;
}

/* Hover micro interaction (lift + ambient glow) */
section.main div[role="option"]:hover{
  transform: translateY(-1px) scale(1.01) !important;
  border: 1px solid rgba(56,189,248,0.26) !important;
  background: linear-gradient(180deg, rgba(26,34,52,0.72) 0%, rgba(12,18,30,0.54) 100%) !important;
  box-shadow:
    0 18px 44px rgba(0,0,0,0.52),
    0 0 0 3px rgba(56,189,248,0.10),
    inset 0 1px 0 rgba(255,255,255,0.06) !important;
}

/* Selected option */
section.main div[role="option"][aria-selected="true"]{
  border: 1px solid rgba(0,255,135,0.34) !important;
  box-shadow:
    0 18px 44px rgba(0,0,0,0.52),
    0 0 0 3px rgba(0,255,135,0.08),
    inset 0 1px 0 rgba(255,255,255,0.06) !important;
}

/* MultiSelect tags (3D pills) */
section.main div[data-testid="stMultiSelect"] span[data-baseweb="tag"]{
  background: linear-gradient(145deg, rgba(26,34,52,0.88), rgba(10,15,24,0.86)) !important;
  border: 1px solid rgba(0,255,135,0.30) !important;
  border-radius: 999px !important;
  color: rgba(0,255,135,0.96) !important;
  padding: 5px 10px !important;
  font-weight: 900 !important;
  letter-spacing: 0.2px !important;
  box-shadow:
    0 14px 30px rgba(0,0,0,0.55),
    inset 0 1px 0 rgba(255,255,255,0.05),
    inset 0 -1px 0 rgba(0,0,0,0.25) !important;
  transition: transform 150ms var(--ease), box-shadow 150ms var(--ease), border 150ms var(--ease) !important;
}
section.main div[data-testid="stMultiSelect"] span[data-baseweb="tag"]:hover{
  transform: translateY(-1px) scale(1.02) !important;
  border: 1px solid rgba(0,255,135,0.42) !important;
  box-shadow:
    0 18px 40px rgba(0,0,0,0.65),
    0 0 0 3px rgba(0,255,135,0.06),
    inset 0 1px 0 rgba(255,255,255,0.06) !important;
}

/* ---------------------------------
   SIDEBAR (Vertical Floating Glass)
   - Premium filters + subtle neon accents
---------------------------------- */
section[data-testid="stSidebar"]{
  background:
    radial-gradient(800px 300px at 20% 0%, rgba(56,189,248,0.10) 0%, rgba(0,0,0,0) 62%),
    radial-gradient(800px 320px at 90% 10%, rgba(0,255,135,0.08) 0%, rgba(0,0,0,0) 64%),
    linear-gradient(180deg, rgba(9,12,18,0.96) 0%, rgba(7,10,16,0.94) 100%) !important;
  border-right: 1px solid rgba(255,255,255,0.08) !important;
  box-shadow: 18px 0 70px rgba(0,0,0,0.72) !important;
  backdrop-filter: blur(14px) !important;
}

section[data-testid="stSidebar"] .block-container{
  padding-top: 1.25rem !important;
  padding-left: 0.9rem !important;
  padding-right: 0.9rem !important;
}

/* Sidebar headers look like premium section separators */
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] h4{
  letter-spacing: -0.01em !important;
}

/* Sidebar widgets: same language but slightly tighter */
section[data-testid="stSidebar"] div[data-testid="stSelectbox"] div[role="combobox"],
section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] div[role="combobox"]{
  background: linear-gradient(180deg, rgba(18,24,37,0.70) 0%, rgba(10,15,24,0.52) 100%) !important;
  border: 1px solid rgba(255,255,255,0.10) !important;
  border-radius: 14px !important;
  min-height: 52px !important;
  box-shadow:
    0 18px 48px rgba(0,0,0,0.58),
    inset 0 1px 0 rgba(255,255,255,0.05) !important;
  transition: transform 180ms var(--ease), border 180ms var(--ease), box-shadow 180ms var(--ease) !important;
}
section[data-testid="stSidebar"] div[data-testid="stSelectbox"] div[role="combobox"]:hover,
section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] div[role="combobox"]:hover{
  border: 1px solid rgba(96,165,250,0.32) !important;
  box-shadow:
    0 0 0 3px rgba(56,189,248,0.08),
    0 22px 60px rgba(0,0,0,0.68),
    inset 0 1px 0 rgba(255,255,255,0.06) !important;
  transform: translateY(-1px) !important;
}
section[data-testid="stSidebar"] div[data-testid="stSelectbox"] div[role="combobox"]:focus-within,
section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] div[role="combobox"]:focus-within{
  border: 1px solid rgba(0,255,135,0.46) !important;
  box-shadow:
    0 0 0 3px rgba(0,255,135,0.06),
    0 24px 64px rgba(0,0,0,0.72),
    inset 0 1px 0 rgba(255,255,255,0.06) !important;
}

/* Sidebar multiselect chips */
section[data-testid="stSidebar"] span[data-baseweb="tag"]{
  background: linear-gradient(145deg, rgba(22,30,46,0.90), rgba(10,15,24,0.86)) !important;
  border: 1px solid rgba(0,255,135,0.22) !important;
  color: rgba(0,255,135,0.92) !important;
  font-weight: 900 !important;
  box-shadow:
    0 12px 26px rgba(0,0,0,0.58),
    inset 0 1px 0 rgba(255,255,255,0.05) !important;
}

/* ---------------------------------
   SEGMENTED CONTROL (Radio -> Segmented Look)
---------------------------------- */
section[data-testid="stSidebar"] div[role="radiogroup"]{
  background: linear-gradient(180deg, rgba(18,24,37,0.65) 0%, rgba(10,15,24,0.45) 100%);
  border: 1px solid rgba(255,255,255,0.10);
  padding: 10px;
  border-radius: 16px;
  box-shadow: 0 18px 48px rgba(0,0,0,0.55), inset 0 1px 0 rgba(255,255,255,0.05);
}

section[data-testid="stSidebar"] div[role="radiogroup"] > label{
  width: 100%;
  margin: 6px 0 !important;
  padding: 10px 12px !important;
  border-radius: 14px !important;
  border: 1px solid rgba(255,255,255,0.08);
  background: rgba(255,255,255,0.03);
  transition: transform 180ms var(--ease), border 180ms var(--ease), box-shadow 180ms var(--ease), background 180ms var(--ease);
  cursor: pointer;
}

section[data-testid="stSidebar"] div[role="radiogroup"] > label:hover{
  transform: translateY(-1px);
  border: 1px solid rgba(56,189,248,0.28);
  box-shadow: 0 0 0 3px rgba(56,189,248,0.08), 0 16px 40px rgba(0,0,0,0.55);
  background: rgba(56,189,248,0.06);
}

section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked){
  border: 1px solid rgba(0,255,135,0.45);
  background: rgba(0,255,135,0.08);
  box-shadow: 0 0 0 3px rgba(0,255,135,0.06), 0 18px 44px rgba(0,0,0,0.62);
}

/* ---------------------------------
   SLIDER UPGRADE (Thicker track + bigger thumb)
---------------------------------- */
section[data-testid="stSidebar"] div[data-testid="stSlider"] [data-baseweb="slider"]{
  padding-top: 12px;
}

section[data-testid="stSidebar"] div[data-testid="stSlider"] [data-baseweb="slider"] > div{
  height: 8px !important;
}

section[data-testid="stSidebar"] div[data-testid="stSlider"] [data-baseweb="thumb"]{
  width: 22px !important;
  height: 22px !important;
  border-radius: 999px !important;
  background: linear-gradient(180deg, rgba(0,255,135,0.92), rgba(56,189,248,0.92)) !important;
  box-shadow: 0 10px 24px rgba(0,0,0,0.65), 0 0 0 5px rgba(0,255,135,0.10) !important;
  border: 1px solid rgba(255,255,255,0.18) !important;
}

section[data-testid="stSidebar"] div[data-testid="stSlider"] [data-baseweb="track"]{
  background: rgba(255,255,255,0.10) !important;
  border-radius: 999px !important;
}

section[data-testid="stSidebar"] div[data-testid="stSlider"] [data-baseweb="fill"]{
  background: linear-gradient(90deg, rgba(0,255,135,0.85), rgba(56,189,248,0.85)) !important;
  border-radius: 999px !important;
}

/* Subtle scrollbar */
::-webkit-scrollbar{ width: 9px; }
::-webkit-scrollbar-track{ background: rgba(255,255,255,0.02); }
::-webkit-scrollbar-thumb{
  background: rgba(255,255,255,0.10);
  border-radius: 10px;
  border: 2px solid rgba(0,0,0,0.25);
}
::-webkit-scrollbar-thumb:hover{ background: rgba(255,255,255,0.16); }

</style>
""",
    unsafe_allow_html=True,
)

PLOTLY_TEMPLATE = "plotly_dark"

# -----------------------------
# Data loading (robust to your folder structure)
# -----------------------------
@st.cache_data
def load_players_data():
    root = Path(__file__).resolve().parents[1]
    raw_dir = root / "data" / "raw"

    # Your real filenames (from screenshot)
    light = raw_dir / "players_data_light-2024_2025.csv"
    full = raw_dir / "players_data-2024_2025.csv"

    # Robust fallbacks (in case you rename)
    if not light.exists():
        candidates = list(raw_dir.glob("players_data_light*2024*2025*.csv"))
        light = candidates[0] if candidates else light
    if not full.exists():
        candidates = list(raw_dir.glob("players_data-*2024*2025*.csv"))
        full = candidates[0] if candidates else full

    if not light.exists() or not full.exists():
        raise FileNotFoundError(
            f"CSV not found.\nExpected:\n- {light}\n- {full}\n"
            f"Check: Are files present under data/raw?"
        )

    df_light = pd.read_csv(light)
    df_full = pd.read_csv(full)
    return df_light, df_full, str(light), str(full)


def safe_numeric(df: pd.DataFrame, cols):
    for c in cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    return df


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    # Ensure numeric
    numeric_cols = [
        "Min", "90s", "Gls", "Ast", "G+A", "xG", "xAG", "npxG", "G-PK",
        "Sh", "SoT", "Tkl", "Int", "Blocks", "Clr", "KP", "PrgP", "PrgC",
        "CrdY", "CrdR", "Age"
    ]
    df = safe_numeric(df, numeric_cols)
    df = df.fillna(0)

    # Avoid divide by zero
    eps = 1e-9
    df["mins"] = df["Min"].clip(lower=0)
    df["p90"] = df["90s"].replace(0, np.nan)

    # Per 90 stats (key for fair comparisons)
    for col in [
        "Gls", "Ast", "G+A", "xG", "xAG", "npxG", "Sh", "SoT", "KP", "PrgP", "PrgC",
        "Tkl", "Int", "Blocks", "Clr", "CrdY", "CrdR"
    ]:
        if col in df.columns:
            df[f"{col}_p90"] = (df[col] / (df["p90"] + eps)).replace([np.inf, -np.inf], 0).fillna(0)

    # Efficiency metrics
    if "SoT" in df.columns and "Sh" in df.columns:
        df["SoT%"] = np.where(df["Sh"] > 0, (df["SoT"] / (df["Sh"] + eps)) * 100.0, 0.0)
    if "Gls" in df.columns and "Sh" in df.columns:
        df["G/Sh"] = np.where(df["Sh"] > 0, (df["Gls"] / (df["Sh"] + eps)) * 100.0, 0.0)

    return df


def kpi_card(label, value, delta=None):
    d_html = f'<div class="delta">{delta}</div>' if delta is not None else ""
    st.markdown(
        f"""
<div class="kpi">
  <div class="label">{label}</div>
  <div class="value">{value}</div>
  {d_html}
</div>
""",
        unsafe_allow_html=True,
    )


def panel_open(title: str, subtitle: str, icon: str = "🎛️"):
    st.markdown(
        f"""
<div class="select-panel">
  <div class="select-panel-inner">
    <div class="select-panel-head">
      <div class="select-panel-ico">{icon}</div>
      <div>
        <div class="select-panel-title">{title}</div>
        <div class="select-panel-sub">{subtitle}</div>
      </div>
    </div>
""",
        unsafe_allow_html=True,
    )


def panel_close():
    st.markdown(
        """
  </div>
</div>
""",
        unsafe_allow_html=True,
    )


def pos_group(pos: str) -> str:
    """Categorize position into DEF/MID/FWD/GK/OTHER"""
    p = (pos or "").upper()
    if "GK" in p:
        return "GK"
    if "DF" in p:
        return "DEF"
    if "MF" in p:
        return "MID"
    if "FW" in p:
        return "FWD"
    return "OTHER"


def render_position_chips(selected_positions):
    """Render premium position chips with category colors"""
    colors = {
        "DEF": "rgba(59,130,246,0.20)",   # blue
        "MID": "rgba(245,158,11,0.20)",   # amber
        "FWD": "rgba(249,115,22,0.20)",   # orange/red
        "GK":  "rgba(168,85,247,0.20)",   # purple
        "OTHER":"rgba(156,163,175,0.12)"
    }
    borders = {
        "DEF": "rgba(59,130,246,0.40)",
        "MID": "rgba(245,158,11,0.42)",
        "FWD": "rgba(249,115,22,0.42)",
        "GK":  "rgba(168,85,247,0.42)",
        "OTHER":"rgba(156,163,175,0.22)"
    }

    chips = []
    for p in selected_positions:
        g = pos_group(p)
        chips.append(
            f"""<span style="display:inline-flex; align-items:center; gap:8px; padding:6px 10px; margin:6px 6px 0 0; border-radius:999px; background:{colors[g]}; border:1px solid {borders[g]}; color: rgba(231,237,246,0.92); font-weight:800; font-size:0.85rem; box-shadow: 0 12px 26px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.05);">{p}</span>"""
        )

    if not chips:
        html = "<div style='color:rgba(154,164,178,0.95); font-size:0.9rem;'>No positions selected.</div>"
    else:
        html = "<div style='display:flex; flex-wrap:wrap; align-items:center;'>" + "".join(chips) + "</div>"

    st.sidebar.markdown(
        f"""
        <div style="
          margin-top:10px;
          padding:10px 10px;
          border-radius:14px;
          background: rgba(255,255,255,0.03);
          border: 1px solid rgba(255,255,255,0.08);
        ">
          <div style="font-weight:900; font-size:0.9rem; color:rgba(231,237,246,0.92); margin-bottom:6px;">
            Position Chips
          </div>
          {html}
        </div>
        """,
        unsafe_allow_html=True
    )


# -----------------------------
# Load
# -----------------------------
try:
    df_light, df_full, lp, fp = load_players_data()
except Exception as e:
    st.error(f"Data load error: {e}")
    st.stop()

df = build_features(df_light.copy())

# Basic sanity columns
required = ["Player", "Squad", "Comp", "Pos", "Age", "Min"]
missing = [c for c in required if c not in df.columns]
if missing:
    st.error(f"Dataset does not contain expected columns: {missing}")
    st.stop()

# -----------------------------
# Sidebar: navigation + global filters
# -----------------------------
st.sidebar.markdown(
    """
<div style="padding: 10px 10px 8px 10px; border-radius: 16px;
            background: linear-gradient(180deg, rgba(18,24,37,0.70) 0%, rgba(10,15,24,0.55) 100%);
            border: 1px solid rgba(255,255,255,0.08);
            box-shadow: 0 24px 70px rgba(0,0,0,0.72), inset 0 1px 0 rgba(255,255,255,0.05);
">
  <div style="font-weight: 900; font-size: 1.05rem; letter-spacing: -0.02em;
              background: linear-gradient(90deg, rgba(231,237,246,0.98), rgba(96,165,250,0.92));
              -webkit-background-clip:text; -webkit-text-fill-color: transparent;">
    Football Analysis Panel
  </div>
  <div style="margin-top: 4px;">
    <span class="badge">2024-2025 • Top 5 Leagues</span>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

st.sidebar.markdown('<div class="hr"></div>', unsafe_allow_html=True)

view = st.sidebar.radio(
    "View",
    ["🌍 Leagues (League Intelligence)", "🏟️ Teams (Club Intelligence)", "👤 Players (Scouting)"],
    index=0,
)

st.sidebar.markdown('<div class="hr"></div>', unsafe_allow_html=True)
st.sidebar.markdown("#### Global Filters")
min_minutes = st.sidebar.slider("Minimum Minutes (Min)", 0, int(df["Min"].max() if len(df) else 0), 600)

positions = sorted(df["Pos"].dropna().unique().tolist())
pos_sel = st.sidebar.multiselect("Position", positions, default=positions)

# Render premium position chips
render_position_chips(pos_sel)

# Apply global filters
gdf = df[(df["Min"] >= min_minutes) & (df["Pos"].isin(pos_sel))].copy()

# Safety check for empty filtered data
if gdf.empty:
    st.sidebar.warning("⚠️ Filters removed all rows. Try lowering Minimum Minutes or selecting more positions.")

# -----------------------------
# Header
# -----------------------------
st.markdown(
    """
<div class="glass">
  <h1 style="margin:0; font-weight: 900;">⚽ Football Analysis • League → Team → Player</h1>
  <div class="small-muted">
    User flow: Select League → Select Team → Player Analysis. Comparison at all levels, 3D visuals, and detailed metrics.
  </div>
</div>
""",
    unsafe_allow_html=True,
)

st.write("")

# -----------------------------
# Aggregation helpers
# -----------------------------
def agg_league(df_in: pd.DataFrame) -> pd.DataFrame:
    if df_in.empty:
        return pd.DataFrame()

    grp = df_in.groupby("Comp", dropna=False)
    out = pd.DataFrame({
        "Players": grp["Player"].nunique(),
        "Clubs": grp["Squad"].nunique(),
        "Total_Min": grp["Min"].sum(),
        "Goals": grp["Gls"].sum(),
        "Assists": grp["Ast"].sum(),
        "xG": grp["xG"].sum(),
        "xAG": grp["xAG"].sum(),
        "Shots": grp["Sh"].sum() if "Sh" in df_in.columns else 0,
        "SoT": grp["SoT"].sum() if "SoT" in df_in.columns else 0,
    }).reset_index()

    total_90s = grp["90s"].sum().replace(0, np.nan).values
    out["Gls_p90"] = (out["Goals"] / (total_90s + 1e-9)).replace([np.inf, -np.inf], 0).fillna(0)
    out["Ast_p90"] = (out["Assists"] / (total_90s + 1e-9)).replace([np.inf, -np.inf], 0).fillna(0)
    out["xG_p90"] = (out["xG"] / (total_90s + 1e-9)).replace([np.inf, -np.inf], 0).fillna(0)
    out["xAG_p90"] = (out["xAG"] / (total_90s + 1e-9)).replace([np.inf, -np.inf], 0).fillna(0)
    out["ShotAcc%"] = np.where(out["Shots"] > 0, (out["SoT"] / (out["Shots"] + 1e-9)) * 100.0, 0.0)

    return out.sort_values("Goals", ascending=False)


def agg_team(df_in: pd.DataFrame) -> pd.DataFrame:
    if df_in.empty:
        return pd.DataFrame()

    grp = df_in.groupby(["Comp", "Squad"], dropna=False)
    out = pd.DataFrame({
        "Players": grp["Player"].nunique(),
        "Total_Min": grp["Min"].sum(),
        "90s": grp["90s"].sum(),
        "Goals": grp["Gls"].sum(),
        "Assists": grp["Ast"].sum(),
        "xG": grp["xG"].sum(),
        "xAG": grp["xAG"].sum(),
        "Shots": grp["Sh"].sum() if "Sh" in df_in.columns else 0,
        "SoT": grp["SoT"].sum() if "SoT" in df_in.columns else 0,
        "KP": grp["KP"].sum() if "KP" in df_in.columns else 0,
        "PrgP": grp["PrgP"].sum() if "PrgP" in df_in.columns else 0,
        "PrgC": grp["PrgC"].sum() if "PrgC" in df_in.columns else 0,
        "Tkl": grp["Tkl"].sum() if "Tkl" in df_in.columns else 0,
        "Int": grp["Int"].sum() if "Int" in df_in.columns else 0,
    }).reset_index()

    out["Gls_p90"] = (out["Goals"] / (out["90s"] + 1e-9)).replace([np.inf, -np.inf], 0).fillna(0)
    out["xG_p90"] = (out["xG"] / (out["90s"] + 1e-9)).replace([np.inf, -np.inf], 0).fillna(0)
    out["KP_p90"] = (out["KP"] / (out["90s"] + 1e-9)).replace([np.inf, -np.inf], 0).fillna(0)
    out["PrgP_p90"] = (out["PrgP"] / (out["90s"] + 1e-9)).replace([np.inf, -np.inf], 0).fillna(0)
    out["Tkl+Int_p90"] = ((out["Tkl"] + out["Int"]) / (out["90s"] + 1e-9)).replace([np.inf, -np.inf], 0).fillna(0)
    out["ShotAcc%"] = np.where(out["Shots"] > 0, (out["SoT"] / (out["Shots"] + 1e-9)) * 100.0, 0.0)

    return out.sort_values(["Comp", "Goals"], ascending=[True, False])


def percentile_rank(series: pd.Series, value: float) -> float:
    s = series.replace([np.inf, -np.inf], np.nan).dropna()
    if len(s) == 0:
        return 0.0
    return float((s < value).mean() * 100.0)


# -----------------------------
# View: LEAGUES
# -----------------------------
if view.startswith("🌍"):
    st.markdown("### 🌍 League Intelligence (Top 5 Leagues Comparison)")

    league_df = agg_league(gdf)

    if league_df.empty:
        st.warning("⚠️ No league data available with current filters.")
        st.stop()

    # KPIs
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        kpi_card("Players", f"{int(league_df['Players'].sum()):,}")
    with c2:
        kpi_card("Clubs", f"{int(league_df['Clubs'].sum()):,}")
    with c3:
        kpi_card("Total Goals", f"{int(league_df['Goals'].sum()):,}")
    with c4:
        kpi_card("Total xG", f"{league_df['xG'].sum():,.1f}")
    with c5:
        kpi_card("Avg Shot Accuracy", f"{league_df['ShotAcc%'].mean():.1f}%")

    st.write("")

    left, right = st.columns([1.25, 1])
    with left:
        st.markdown("#### Inter-League Comparison (Interactive)")

        panel_open("Metric Selection", "Which metric do you want to compare leagues by?", "📌")

        metric_options = {
            "⚽ Goals": "Goals",
            "🅰️ Assists": "Assists",
            "📈 xG": "xG",
            "🧠 xAG": "xAG",
            "🔥 Goals/90": "Gls_p90",
            "📊 xG/90": "xG_p90",
            "🎯 Shot Accuracy%": "ShotAcc%",
        }
        metric_label = st.selectbox("Metric", list(metric_options.keys()), index=4)
        metric = metric_options[metric_label]

        panel_close()

        st.markdown(f'<span class="badge">Selection: {metric}</span>', unsafe_allow_html=True)

        fig = px.bar(
            league_df.sort_values(metric, ascending=False),
            x="Comp",
            y=metric,
            color=metric,
            color_continuous_scale="Viridis",
            template=PLOTLY_TEMPLATE,
        )
        fig.update_layout(height=420, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.markdown("#### 3D League Map (Offensive Profile)")
        fig3d = px.scatter_3d(
            league_df,
            x="xG_p90",
            y="Gls_p90",
            z="ShotAcc%",
            color="Goals",
            size="Players",
            hover_name="Comp",
            template=PLOTLY_TEMPLATE,
            color_continuous_scale="Turbo",
        )
        fig3d.update_layout(height=420, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig3d, use_container_width=True)

    st.markdown("#### League Summary Table (Sortable)")
    show_cols = ["Comp", "Players", "Clubs", "Goals", "Assists", "xG", "xAG", "Gls_p90", "xG_p90", "ShotAcc%"]
    st.dataframe(
        league_df[show_cols].style.background_gradient(
            subset=["Goals", "xG", "Gls_p90", "xG_p90"], cmap="viridis"
        ),
        use_container_width=True,
        height=320,
    )

    st.info("To move to the team level, select **🏟️ Teams** from the left menu and choose a league.")

# -----------------------------
# View: TEAMS
# -----------------------------
elif view.startswith("🏟️"):
    st.markdown("### 🏟️ Club Intelligence (Intra-League Team Comparison)")

    leagues = sorted(gdf["Comp"].unique().tolist())
    if not leagues:
        st.warning("⚠️ No data left due to filters. Loosen minimum minutes / position filters.")
        st.stop()

    panel_open("League Selection", "Select a league to start team analysis.", "🏆")
    sel_league = st.selectbox("Select League", leagues, index=0)
    panel_close()

    ldf = gdf[gdf["Comp"] == sel_league].copy()
    teams_df = agg_team(ldf)

    if teams_df.empty:
        st.warning("⚠️ No team data available for this league with current filters.")
        st.stop()

    # Team selection
    teams = sorted(teams_df["Squad"].unique().tolist())
    default_teams = teams[:3] if len(teams) >= 3 else teams

    panel_open("Team Comparison", "Select 2–6 teams to compare radar and 3D profiles.", "🏟️")
    pick_teams = st.multiselect("Teams to compare (2-6 recommended)", teams, default=default_teams)
    panel_close()

    # KPIs (league within)
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        kpi_card("League", sel_league)
    with c2:
        kpi_card("Teams", f"{teams_df['Squad'].nunique():,}")
    with c3:
        kpi_card("Total Goals", f"{int(teams_df['Goals'].sum()):,}")
    with c4:
        kpi_card("Total xG", f"{teams_df['xG'].sum():,.1f}")
    with c5:
        kpi_card("Avg Shot Accuracy", f"{teams_df['ShotAcc%'].mean():.1f}%")

    st.write("")

    colA, colB = st.columns([1.2, 1])
    with colA:
        st.markdown("#### Teams: Offensive Efficiency (xG vs Goals)")
        fig = px.scatter(
            teams_df,
            x="xG_p90",
            y="Gls_p90",
            size="90s",
            color="ShotAcc%",
            hover_name="Squad",
            template=PLOTLY_TEMPLATE,
            color_continuous_scale="Plasma",
        )
        fig.add_hline(
            y=teams_df["Gls_p90"].mean(),
            line_width=1,
            line_dash="dot",
            line_color="rgba(255,255,255,0.30)",
        )
        fig.add_vline(
            x=teams_df["xG_p90"].mean(),
            line_width=1,
            line_dash="dot",
            line_color="rgba(255,255,255,0.30)",
        )
        fig.update_layout(height=450, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig, use_container_width=True)

    with colB:
        st.markdown("#### 3D Team Profiles (Creativity/Pressing/Finishing)")
        fig3d = px.scatter_3d(
            teams_df,
            x="KP_p90",
            y="PrgP_p90",
            z="Tkl+Int_p90",
            color="Gls_p90",
            size="Players",
            hover_name="Squad",
            template=PLOTLY_TEMPLATE,
            color_continuous_scale="Turbo",
        )
        fig3d.update_layout(height=450, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig3d, use_container_width=True)

    st.markdown("#### Radar: Style Comparison of Selected Teams")
    radar_metrics = ["Gls_p90", "xG_p90", "KP_p90", "PrgP_p90", "Tkl+Int_p90", "ShotAcc%"]
    rbase = teams_df.copy()

    norm = {}
    for m in radar_metrics:
        s = rbase[m].replace([np.inf, -np.inf], np.nan).fillna(0)
        mn, mx = float(s.min()), float(s.max())
        denom = (mx - mn) if (mx - mn) > 1e-9 else 1.0
        norm[m] = (s - mn) / denom

    rbase_norm = rbase.copy()
    for m in radar_metrics:
        rbase_norm[m] = norm[m]

    selected_for_radar = rbase_norm[rbase_norm["Squad"].isin(pick_teams)].copy() if pick_teams else rbase_norm.head(5)

    figR = go.Figure()
    for _, row in selected_for_radar.iterrows():
        figR.add_trace(
            go.Scatterpolar(
                r=[row[m] for m in radar_metrics] + [row[radar_metrics[0]]],
                theta=radar_metrics + [radar_metrics[0]],
                fill="toself",
                name=row["Squad"],
            )
        )
    figR.update_layout(
        template=PLOTLY_TEMPLATE,
        polar=dict(radialaxis=dict(visible=True, range=[0, 1])),
        height=520,
        margin=dict(l=10, r=10, t=40, b=10),
        legend=dict(orientation="h"),
    )
    st.plotly_chart(figR, use_container_width=True)

    st.markdown("#### Team Table (Ranking)")
    cols = ["Squad", "Players", "90s", "Goals", "xG", "Gls_p90", "xG_p90", "KP_p90", "PrgP_p90", "Tkl+Int_p90", "ShotAcc%"]
    st.dataframe(
        teams_df[cols].sort_values("Goals", ascending=False).style.background_gradient(
            subset=["Goals", "xG", "Gls_p90", "xG_p90"], cmap="viridis"
        ),
        use_container_width=True,
        height=360,
    )

    st.info("To move to the player level, select **👤 Players** from the left menu and choose a team.")

# -----------------------------
# View: PLAYERS
# -----------------------------
else:
    st.markdown("### 👤 Scouting (Intra-Team Player Statistics Comparison)")

    leagues = sorted(gdf["Comp"].unique().tolist())
    if not leagues:
        st.warning("⚠️ No data left due to filters. Loosen minimum minutes / position filters.")
        st.stop()

    panel_open("League & Team Selection", "Filter the scouting screen by selecting a league and team below.", "🧭")
    cL, cT = st.columns([1, 1.2])
    with cL:
        sel_league = st.selectbox("League", leagues, index=0)
    ldf = gdf[gdf["Comp"] == sel_league].copy()
    teams = sorted(ldf["Squad"].unique().tolist())
    with cT:
        sel_team = st.selectbox("Team", teams, index=0)
    panel_close()

    tdf = ldf[ldf["Squad"] == sel_team].copy()
    if len(tdf) == 0:
        st.warning("⚠️ No players found for this team based on filters.")
        st.stop()

    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        kpi_card("League", sel_league)
    with c2:
        kpi_card("Team", sel_team)
    with c3:
        kpi_card("Players", f"{tdf['Player'].nunique():,}")
    with c4:
        kpi_card("Team Goals", f"{int(tdf['Gls'].sum()):,}")
    with c5:
        kpi_card("Team xG", f"{tdf['xG'].sum():,.1f}")

    st.write("")

    players = sorted(tdf["Player"].unique().tolist())
    default_players = players[:2] if len(players) >= 2 else players

    panel_open("Player Selection", "Select 2–5 players: radar + percentile + 3D map update automatically.", "👥")
    pick_players = st.multiselect("Players to compare (2-5 recommended)", players, default=default_players)
    panel_close()

    panel_open("Analysis Template", "Change metrics with one click using presets like Attack / Creativity / Defense.", "🧩")
    preset = st.selectbox(
        "Template (metric set)",
        [
            "Attack (Goals/Shots/xG)",
            "Creativity (Assists/xAG/KP/PrgP)",
            "Progression (PrgC/Touches/Carries)",
            "Defense (Tkl/Int/Blocks/Clr)",
            "Discipline (Cards)",
        ],
        index=0,
    )
    panel_close()

    # Robust metric selection with fallbacks
    if preset == "Attack (Goals/Shots/xG)":
        metrics = ["Gls_p90", "xG_p90", "Sh_p90", "SoT_p90", "SoT%", "G/Sh"]
    elif preset == "Creativity (Assists/xAG/KP/PrgP)":
        metrics = ["Ast_p90", "xAG_p90", "KP_p90", "PrgP_p90", "PrgC_p90"]
    elif preset == "Progression (PrgC/Touches/Carries)":
        preferred = ["PrgC_p90", "PrgP_p90", "PrgR", "PrgC", "PrgP"]
        metrics = [m for m in preferred if m in tdf.columns]
        if not metrics:
            metrics = ["PrgC_p90"] if "PrgC_p90" in tdf.columns else ["PrgP_p90"]
    elif preset == "Defense (Tkl/Int/Blocks/Clr)":
        metrics = ["Tkl_p90", "Int_p90", "Blocks_p90", "Clr_p90"]
    else:
        metrics = ["CrdY_p90", "CrdR_p90"]

    metrics = [m for m in metrics if m in tdf.columns]
    if not metrics:
        st.warning("⚠️ Metrics in this template were not found in the dataset (may not be in the light file).")
        st.stop()

    left, right = st.columns([1.15, 1])

    with left:
        st.markdown("#### 3D Player Map (Scouting)")
        axis_candidates = metrics[:]
        while len(axis_candidates) < 3:
            axis_candidates.append(metrics[-1])
        x, y, z = axis_candidates[0], axis_candidates[1], axis_candidates[2]

        fig3d = px.scatter_3d(
            tdf,
            x=x,
            y=y,
            z=z,
            color="Pos",
            size="Min",
            hover_name="Player",
            template=PLOTLY_TEMPLATE,
        )
        fig3d.update_layout(height=460, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig3d, use_container_width=True)

    with right:
        st.markdown("#### Distribution (Intra-Team) + Outlier Detection")

        panel_open("Distribution Metric", "Discover intra-team distribution/outliers with a histogram.", "📈")

        dist_metric_options = {f"📊 {m}": m for m in metrics}
        dist_metric_label = st.selectbox("Distribution Metric", list(dist_metric_options.keys()), index=0)
        dist_metric = dist_metric_options[dist_metric_label]

        panel_close()

        figH = px.histogram(
            tdf,
            x=dist_metric,
            nbins=18,
            color="Pos",
            template=PLOTLY_TEMPLATE,
        )
        figH.update_layout(height=460, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(figH, use_container_width=True)

    st.markdown("#### Radar: Profile Comparison of Selected Players (Intra-team normalized)")
    rbase = tdf.copy()

    norm = {}
    for m in metrics:
        s = rbase[m].replace([np.inf, -np.inf], np.nan).fillna(0)
        mn, mx = float(s.min()), float(s.max())
        denom = (mx - mn) if (mx - mn) > 1e-9 else 1.0
        norm[m] = (s - mn) / denom

    rbase_norm = rbase.copy()
    for m in metrics:
        rbase_norm[m] = norm[m]

    pr = rbase_norm[rbase_norm["Player"].isin(pick_players)].copy() if pick_players else rbase_norm.head(3)

    figR = go.Figure()
    for _, row in pr.iterrows():
        figR.add_trace(
            go.Scatterpolar(
                r=[row[m] for m in metrics] + [row[metrics[0]]],
                theta=metrics + [metrics[0]],
                fill="toself",
                name=row["Player"],
            )
        )
    figR.update_layout(
        template=PLOTLY_TEMPLATE,
        polar=dict(radialaxis=dict(visible=True, range=[0, 1])),
        height=540,
        margin=dict(l=10, r=10, t=40, b=10),
        legend=dict(orientation="h"),
    )
    st.plotly_chart(figR, use_container_width=True)

    st.markdown("#### Player Table (with Intra-Team Percentile)")
    tdf_view = tdf[["Player", "Pos", "Age", "Min"] + metrics].copy()

    # Robust percentile calculation
    for m in metrics:
        base_series = pd.to_numeric(tdf[m], errors="coerce")
        vals = pd.to_numeric(tdf_view[m], errors="coerce")

        def _pct(v):
            if pd.isna(v):
                return 0.0
            return percentile_rank(base_series, float(v))

        tdf_view[m + "_pct"] = vals.apply(_pct)

    panel_open("Sorting", "Which metric do you want to sort the table by?", "🧮")

    sort_metric_options = {f"🔢 {m}": m for m in metrics}
    sort_col_label = st.selectbox("Sort By", list(sort_metric_options.keys()), index=0)
    sort_col = sort_metric_options[sort_col_label]

    panel_close()

    tdf_view = tdf_view.sort_values(sort_col, ascending=False)

    st.dataframe(
        tdf_view.style.background_gradient(subset=metrics, cmap="viridis"),
        use_container_width=True,
        height=420,
    )

    st.caption(
        "Note: Per-90 metrics (…_p90) provide fair comparison based on minutes. "
        "You can reduce noise by increasing the minimum minutes in global filters."
    )