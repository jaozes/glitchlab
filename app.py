import streamlit as st
import numpy as np
from PIL import Image
import io
import time
from datetime import datetime

from glitch_engine import apply_glitch_python

# --- Page Config ---
st.set_page_config(
    page_title="GlitchLab PY_CORE",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- Custom CSS for Cyberpunk Dark Theme ---
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap');

html, body, [class*="css"] {
    font-family: 'JetBrains Mono', monospace !important;
}

/* Main background */
.stApp {
    background-color: #0a0a0a !important;
    color: #ededed !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #0d0d0d !important;
    border-right: 1px solid #222 !important;
}

/* Headers */
h1, h2, h3, h4, h5, h6 {
    color: #ededed !important;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

/* Cyan accent */
.stButton > button {
    background-color: #06b6d4 !important;
    color: #000 !important;
    border: none !important;
    border-radius: 2px !important;
    font-weight: bold !important;
    text-transform: uppercase !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.1em !important;
    box-shadow: 0 0 20px rgba(6,182,212,0.2) !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover {
    background-color: #22d3ee !important;
    box-shadow: 0 0 30px rgba(6,182,212,0.4) !important;
}
.stButton > button:active {
    transform: scale(0.95) !important;
}

/* Secondary / Danger buttons */
button[kind="secondary"] {
    background-color: transparent !important;
    color: #7f1d1d !important;
    border: 1px solid #450a0a !important;
    box-shadow: none !important;
}
button[kind="secondary"]:hover {
    background-color: rgba(127,29,29,0.1) !important;
    color: #ef4444 !important;
    border-color: #ef4444 !important;
}

/* Sliders */
[data-testid="stSlider"] > div > div > div {
    background-color: #222 !important;
}
[data-testid="stSlider"] [role="slider"] {
    background-color: #06b6d4 !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    border: 2px dashed #333 !important;
    border-radius: 8px !important;
    background-color: transparent !important;
}
[data-testid="stFileUploader"]:hover {
    border-color: rgba(6,182,212,0.5) !important;
    background-color: rgba(6,182,212,0.05) !important;
}

/* Images */
[data-testid="stImage"] img {
    border: 1px solid #222 !important;
}

/* Scrollbars */
::-webkit-scrollbar {
    width: 4px;
}
::-webkit-scrollbar-track {
    background: transparent;
}
::-webkit-scrollbar-thumb {
    background: #222;
    border-radius: 10px;
}
::-webkit-scrollbar-thumb:hover {
    background: #333;
}

/* Checkbox */
.stCheckbox > label {
    color: #aaa !important;
    font-size: 0.7rem !important;
    text-transform: uppercase !important;
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# --- Session State ---
defaults = {
    "rgbSplit": 0,
    "displacement": 0,
    "noise": 0,
    "scanlines": 0,
    "blockScale": 15,
    "glitchSeed": 0.5,
    "show_original": False,
    "logs": [
        "[SYSTEM] Kernel inicializado.",
        "[SYSTEM] Python Runtime: v3.x (Nativo)",
        "[SYSTEM] Módulo NumPy: Carregado",
        "[SYSTEM] Motor GlitchLab: Pronto (PYTHON_CORE)",
    ],
    "image": None,
    "file_name": None,
}

for key, val in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = val


def add_log(message):
    ts = datetime.now().strftime("%H:%M:%S")
    st.session_state.logs.append(f"[{ts}] {message}")


# --- Header ---
col_header_left, col_header_right = st.columns([3, 1])
with col_header_left:
    st.markdown(
        """
        <div style="display:flex;align-items:center;gap:12px;margin-bottom:1rem;">
            <div style="width:40px;height:40px;background:#06b6d4;display:flex;align-items:center;justify-content:center;border-radius:2px;box-shadow:0 0 15px rgba(6,182,212,0.3);">
                <span style="font-size:22px;">⚡</span>
            </div>
            <div>
        <h1 style="font-size:1.5rem;margin:0;letter-spacing:-0.05em;">GlitchLab <span style="color:#06b6d4;font-size:0.7rem;margin-left:4px;">PY_CORE</span></h1>
                <p style="font-size:0.6rem;color:#06b6d4;opacity:0.8;letter-spacing:0.2em;margin:0;text-transform:uppercase;">Aceleração Python Nativa Ativada</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col_header_right:
    st.markdown(
        """
        <div style="text-align:right;opacity:0.4;font-size:0.6rem;letter-spacing:0.05em;margin-top:8px;">
            <div>Kernel: Python Pronto</div>
            <div>Backend: NumPy / Nativo</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# --- Sidebar Controls ---
with st.sidebar:
    st.markdown("<h3 style='font-size:0.7rem;letter-spacing:0.15em;color:#06b6d4;'>⚡ Gerenciamento de Assets</h3>", unsafe_allow_html=True)

    uploaded_file = st.file_uploader("Inicializar Fonte", type=["png", "jpg", "jpeg", "webp", "bmp"], label_visibility="collapsed")

    if uploaded_file is not None:
        if st.session_state.file_name != uploaded_file.name:
            st.session_state.image = Image.open(uploaded_file).convert("RGBA")
            st.session_state.file_name = uploaded_file.name
            st.session_state.glitchSeed = np.random.random()
            add_log(f"[INPUT] Imagem carregada: {uploaded_file.name} ({st.session_state.image.width}x{st.session_state.image.height})")
            st.rerun()

    if st.session_state.image is not None:
        st.markdown("<hr style='border-color:#222;margin:1.5rem 0;'>", unsafe_allow_html=True)
        st.markdown("<h3 style='font-size:0.7rem;letter-spacing:0.15em;color:#06b6d4;'>⚙️ Filtros Lógicos (NumPy)</h3>", unsafe_allow_html=True)

        st.session_state.rgbSplit = st.slider(
            "Separação RGB",
            min_value=0,
            max_value=100,
            value=st.session_state.rgbSplit,
            step=1,
            format="%d%%",
        )
        st.session_state.displacement = st.slider(
            "Deslocamento",
            min_value=0,
            max_value=100,
            value=st.session_state.displacement,
            step=1,
            format="%d%%",
        )
        st.session_state.noise = st.slider(
            "Ruído",
            min_value=0,
            max_value=100,
            value=st.session_state.noise,
            step=1,
            format="%d%%",
        )
        st.session_state.scanlines = st.slider(
            "Scanlines",
            min_value=0,
            max_value=100,
            value=st.session_state.scanlines,
            step=1,
            format="%d%%",
        )

        st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)

        col_seed, col_spacer = st.columns([1, 2])
        with col_seed:
            if st.button("🎲 Atualizar Seed", use_container_width=True):
                st.session_state.glitchSeed = np.random.random()
                add_log("[SYSTEM] Pool de entropia atualizado.")
                st.rerun()

        st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)

        if st.button("📥 Exportar Targa/PNG", use_container_width=True):
            add_log("[SYSTEM] Render exportado com sucesso.")

        if st.button("🗑 Limpar Buffer", type="secondary", use_container_width=True):
            st.session_state.image = None
            st.session_state.file_name = None
            add_log("[SYSTEM] Buffer limpo.")
            st.rerun()

    # System Console
    st.markdown("<hr style='border-color:#222;margin:1.5rem 0;'>", unsafe_allow_html=True)
    st.markdown("<h3 style='font-size:0.6rem;letter-spacing:0.15em;color:#444;'>💻 Console do Sistema</h3>", unsafe_allow_html=True)

    log_html = '<div style="background:#000;border:1px solid #222;padding:8px;height:180px;overflow-y:auto;font-size:0.6rem;line-height:1.4;color:#06b6d4;opacity:0.7;">'
    for line in st.session_state.logs[-50:]:
        color = "#ef4444" if "[ERROR]" in line else "#06b6d4"
        log_html += f'<div style="color:{color};">{line}</div>'
    log_html += "</div>"
    st.markdown(log_html, unsafe_allow_html=True)

# --- Main Preview Area ---
main_container = st.container()

with main_container:
    if st.session_state.image is None:
        st.markdown(
            """
            <div style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:60vh;text-align:center;gap:1rem;">
                <div style="font-size:6rem;opacity:0.1;color:#06b6d4;">⚡</div>
                <div>
                    <p style="font-size:1.5rem;font-weight:bold;letter-spacing:-0.05em;text-transform:uppercase;opacity:0.3;margin:0;">GlitchLab Python Shell</p>
                    <p style="font-size:0.6rem;letter-spacing:0.3em;text-transform:uppercase;color:#06b6d4;opacity:0.3;margin-top:4px;">Sistema Pronto para Processamento</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        img = st.session_state.image
        img_array = np.array(img)

        settings = {
            "rgbSplit": st.session_state.rgbSplit / 100.0,
            "displacement": st.session_state.displacement / 100.0,
            "noise": st.session_state.noise / 100.0,
            "scanlines": st.session_state.scanlines / 100.0,
            "blockScale": st.session_state.blockScale,
            "glitchSeed": st.session_state.glitchSeed,
        }

        if st.session_state.show_original:
            display_array = img_array
        else:
            display_array = apply_glitch_python(img_array, settings)

        display_img = Image.fromarray(display_array)

        # Preview with decorative corners
        st.markdown(
            """
            <style>
            .glitch-frame {
                position: relative;
                display: inline-block;
                border: 1px solid #222;
                background: rgba(0,0,0,0.4);
            }
            .glitch-frame::before, .glitch-frame::after,
            .glitch-frame .corner-tl, .glitch-frame .corner-tr,
            .glitch-frame .corner-bl, .glitch-frame .corner-br {
                content: '';
                position: absolute;
                width: 24px;
                height: 24px;
                border-color: #06b6d4;
                border-style: solid;
                pointer-events: none;
            }
            .glitch-frame .corner-tl { top: 0; left: 0; border-width: 1px 0 0 1px; }
            .glitch-frame .corner-tr { top: 0; right: 0; border-width: 1px 1px 0 0; }
            .glitch-frame .corner-bl { bottom: 0; left: 0; border-width: 0 0 1px 1px; }
            .glitch-frame .corner-br { bottom: 0; right: 0; border-width: 0 1px 1px 0; }
            </style>
            <div style="display:flex;justify-content:center;align-items:center;padding:2rem;">
                <div class="glitch-frame">
                    <div class="corner-tl"></div>
                    <div class="corner-tr"></div>
                    <div class="corner-bl"></div>
                    <div class="corner-br"></div>
            """,
            unsafe_allow_html=True,
        )

        st.image(display_img, use_container_width=True)

        st.markdown("</div></div>", unsafe_allow_html=True)

        # Controls below image
        col_compare, col_download = st.columns([1, 1])

        with col_compare:
            show_orig = st.checkbox("👁 Clique para ver original", value=st.session_state.show_original)
            if show_orig != st.session_state.show_original:
                st.session_state.show_original = show_orig
                st.rerun()

        with col_download:
            buf = io.BytesIO()
            display_img.save(buf, format="PNG")
            st.download_button(
                label="📥 Baixar PNG",
                data=buf.getvalue(),
                file_name="glitchlab-py-output.png",
                mime="image/png",
                use_container_width=True,
            )

