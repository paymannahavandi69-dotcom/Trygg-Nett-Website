import streamlit as st
import requests
import threading
import uvicorn
import time
import os
import sys
from dotenv import load_dotenv

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from backend.main import app as fastapi_app

load_dotenv()

@st.cache_resource
def start_backend():
    def run():
        uvicorn.run(fastapi_app, host="127.0.0.1", port=8000, log_level="warning")
    thread = threading.Thread(target=run, daemon=True)
    thread.start()
    time.sleep(3) 
    return True

start_backend()

st.set_page_config(page_title="Trygg Nett AI", page_icon="🛡️", layout="wide", initial_sidebar_state="expanded")

custom_css = """
<style>
    .stApp {
        background: linear-gradient(135deg, #0b0f19 0%, #1a2332 100%) !important;
    }
    
    header, [data-testid="stHeader"] {
        background-color: transparent !important;
        background: none !important;
        box-shadow: none !important;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    [data-testid="collapsedControl"] {
        display: block !important;
        visibility: visible !important;
        z-index: 9999999 !important;
        background-color: #1e293b !important;
        border-radius: 8px !important;
        padding: 8px 12px !important;
        top: 15px !important;
        left: 15px !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.5) !important;
        border: 1px solid #475569 !important;
    }
    [data-testid="collapsedControl"]:hover {
        background-color: #3b82f6 !important;
        border-color: #3b82f6 !important;
    }
    [data-testid="collapsedControl"] svg {
        fill: #ffffff !important;
        color: #ffffff !important;
        width: 20px !important;
        height: 20px !important;
    }

    [data-testid="stSidebarCollapseButton"] {
        background-color: #1e293b !important;
        border-radius: 8px !important;
        border: 1px solid #475569 !important;
        margin-top: 10px !important;
    }
    [data-testid="stSidebarCollapseButton"]:hover {
        background-color: #3b82f6 !important;
    }
    [data-testid="stSidebarCollapseButton"] svg {
        fill: #ffffff !important;
        color: #ffffff !important;
    }

    .stButton>button, div[data-testid="stForm"] button {
        background: linear-gradient(90deg, #3b82f6 0%, #8b5cf6 100%) !important;
        color: white !important; 
        border: 1px solid #475569 !important; 
        border-radius: 10px;
        padding: 10px 24px; 
        font-weight: 600; 
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.3);
        width: 100%;
    }
    
    .stButton>button[kind="secondary"] {
        background: #1e293b !important;
        border: 1px solid #475569 !important;
    }
    .stButton>button[kind="secondary"]:hover {
        background: #334155 !important;
    }

    .stApp p, .stApp span, .stApp label, .stApp li, .stApp h1, .stApp h2, .stApp h3, .stApp h4 {
        color: #ffffff !important;
    }

    .custom-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 15px 20px;
        background-color: rgba(15, 23, 42, 0.8);
        backdrop-filter: blur(10px);
        border: 1px solid #334155;
        border-radius: 15px;
        margin-bottom: 20px;
    }
    
    .header-left { display: flex; align-items: center; gap: 15px; }
    .header-logo { font-size: 28px; }
    .header-title { font-size: 22px; font-weight: bold; color: #ffffff !important; letter-spacing: 1px; }
    .header-right {
        font-size: 14px; color: #3b82f6 !important; font-weight: 600;
        background: rgba(59, 130, 246, 0.1); padding: 8px 15px;
        border-radius: 20px; border: 1px solid rgba(59, 130, 246, 0.3);
    }

    .custom-footer {
        text-align: center; padding: 20px; margin-top: 50px;
        border-top: 1px solid #334155; font-size: 14px; color: #94a3b8 !important;
    }
    .custom-footer a { color: #3b82f6 !important; text-decoration: none; font-weight: bold; }

    [data-testid="stSidebar"] {
        background-color: #0f172a !important;
        border-right: 1px solid #334155;
    }

    [data-testid="stSidebar"] [data-testid="stExpander"] {
        background-color: #1e293b !important;
        border: 1px solid #334155 !important;
        border-radius: 10px !important;
        margin-bottom: 10px;
    }

    [data-testid="stExpander"] {
        background-color: #1e293b !important;
        border: 1px solid #334155 !important;
        border-radius: 10px !important;
    }
    [data-testid="stExpander"] summary { background-color: #0f172a !important; }
    [data-testid="stExpander"] summary * { color: #ffffff !important; }
    [data-testid="stExpander"] div[role="region"] { background-color: #1e293b !important; }
    [data-testid="stExpander"] div[role="region"] * { color: #ffffff !important; }

    .stTabs [data-baseweb="tab-list"] { gap: 10px; background-color: transparent; flex-wrap: wrap; }
    .stTabs [data-baseweb="tab"] {
        background-color: #1e293b !important; border-radius: 10px;
        padding: 10px 20px; border: 1px solid #334155 !important;
    }
    .stTabs [aria-selected="true"] { background-color: #3b82f6 !important; border: 1px solid #3b82f6 !important; }
    .stTabs [aria-selected="true"] * { color: #ffffff !important; font-weight: bold !important; }

    textarea, .stChatInput textarea {
        background-color: #1e293b !important; border: 1px solid #334155 !important;
        color: #ffffff !important; -webkit-text-fill-color: #ffffff !important; border-radius: 10px !important;
    }

    [data-testid="stChatMessage"] {
        background-color: #1e293b !important; border: 1px solid #334155 !important; border-radius: 15px !important;
    }
    [data-testid="stChatMessageContent"] * { color: #ffffff !important; }

    [data-testid="stFileUploader"] section {
        background-color: #1e293b !important; border: 2px dashed #3b82f6 !important; border-radius: 10px !important;
    }
    [data-testid="stFileUploader"] section * { color: #ffffff !important; }
    [data-testid="stFileUploader"] section button { background-color: #3b82f6 !important; color: #ffffff !important; }

    .stTextArea textarea { background-color: #1e293b !important; color: #ffffff !important; border: 1px solid #334155 !important; }

    div[data-testid="stAlert"], div[data-testid="stAlertContentSuccess"], div[data-testid="stAlertContentError"], div[data-testid="stAlertContentInfo"], div[data-testid="stAlertContentWarning"], .stAlert {
        background-color: #1e293b !important; border: 1px solid #334155 !important; border-radius: 10px !important; color: #ffffff !important;
    }
    div[data-testid="stAlert"] *, div[data-testid="stAlertContentSuccess"] *, div[data-testid="stAlertContentError"] *, .stAlert * {
        color: #ffffff !important; fill: #ffffff !important;
    }
    div[data-testid="stAlert"] svg { fill: #3b82f6 !important; }

    [data-testid="stChatInput"] { background-color: #0b0f19 !important; }
    [data-testid="stChatInput"] > div { background-color: #1e293b !important; border: 1px solid #334155 !important; }

    .stMarkdown table { width: 100% !important; border-collapse: collapse !important; margin: 15px 0 !important; background-color: #1e293b !important; }
    .stMarkdown th { background-color: #0f172a !important; color: #ffffff !important; border: 1px solid #334155 !important; padding: 12px !important; font-weight: bold !important; }
    .stMarkdown td { background-color: #1e293b !important; color: #ffffff !important; border: 1px solid #334155 !important; padding: 10px !important; }

    audio { width: 100% !important; background-color: #1e293b !important; border-radius: 10px !important; }

    @media (max-width: 768px) {
        [data-testid="stSidebar"] {
            width: 250px !important;
            min-width: 250px !important;
            max-width: 250px !important;
            position: fixed !important;
            left: 0 !important;
            top: 0 !important;
            bottom: 0 !important;
            z-index: 99999 !important;
            overflow-y: auto !important;
        }

        .block-container {
            margin-left: 250px !important;
            width: calc(100vw - 250px) !important;
            padding-left: 10px !important;
            padding-right: 10px !important;
            padding-top: 10px !important;
        }
        
        [data-testid="stSidebar"][aria-expanded="false"] ~ section .block-container {
             margin-left: 0 !important;
             width: 100vw !important;
        }

        .custom-header { 
            flex-direction: column !important; 
            text-align: center !important; 
            gap: 10px !important; 
            padding: 10px !important; 
            margin-top: 45px !important; 
        }
        
        .header-title { font-size: 16px !important; }
        .header-right { font-size: 12px !important; padding: 5px 10px !important; }
        
        .stApp h1 { font-size: 1.5rem !important; }
        .stApp h2 { font-size: 1.2rem !important; }
        .stApp h3 { font-size: 1rem !important; }
        .stApp p, .stApp span, .stApp li { font-size: 12px !important; line-height: 1.3 !important; }
        
        .stTabs [data-baseweb="tab-list"] { 
            flex-wrap: nowrap !important; 
            overflow-x: auto !important; 
            display: flex !important;
            gap: 5px !important;
            width: 100% !important;
            padding-bottom: 5px !important;
        }
        .stTabs [data-baseweb="tab"] { 
            padding: 8px 10px !important; 
            white-space: nowrap !important; 
            font-size: 12px !important; 
        }
        
        .stButton>button { padding: 8px 10px !important; font-size: 12px !important; }
        
        [data-testid="column"] {
            flex: 1 1 calc(50% - 10px) !important;
            min-width: unset !important;
        }

        .stMarkdown table { display: block !important; overflow-x: auto !important; white-space: nowrap !important; }
        
        [data-testid="stChatMessage"] { padding: 10px !important; }
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

header_html = """
<div class="custom-header">
    <div class="header-left">
        <span class="header-logo">🛡️</span>
        <span class="header-title">Trygg Nett AI Dashboard</span>
    </div>
    <div class="header-right">
        ● System Online
    </div>
</div>
"""
st.markdown(header_html, unsafe_allow_html=True)

col_nav1, col_nav2, col_nav3 = st.columns([1, 1, 4])
with col_nav1:
    if st.button("🔄 Refresh", use_container_width=True):
        st.rerun()
with col_nav2:
    if st.button("🗑️ Clear All", use_container_width=True):
        st.session_state.clear()
        st.rerun()

with st.sidebar:
    st.markdown("<h2 style='text-align: center; margin-bottom: 0;'>Trygg Nett</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 0.8rem; color: #94a3b8;'>Enterprise AI Panel</p>", unsafe_allow_html=True)
    st.divider()
    
    st.markdown("### 🏢 Om Selskapet")
    st.markdown("Din trygge IT-partner. Vi leverer praktiske og tilpassede tekniske løsninger for små og mellomstore bedrifter i Oslo, Akershus og hele Norge.")
    
    with st.expander("💻 IT-support"):
        st.image("https://images.unsplash.com/photo-1555066931-4365d14bab8c?auto=format&fit=crop&w=300&q=80", use_container_width=True)
        st.write("Rask og løsningsorientert hjelp når teknologien stopper opp.")
        
    with st.expander("🌐 Nettverk og server"):
        st.image("https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=300&q=80", use_container_width=True)
        st.write("Stabile nettverk, sterkt Wi-Fi og solid serverdrift.")
        
    with st.expander("📹 Kameraovervåking"):
        st.image("https://images.unsplash.com/photo-1557862921-37829c790f19?auto=format&fit=crop&w=300&q=80", use_container_width=True)
        st.write("Trygghet for lokaler, ansatte og verdier.")
        
    with st.expander("📊 Møteromssystemer"):
        st.image("https://images.unsplash.com/photo-1517048676732-d65bc937f952?auto=format&fit=crop&w=300&q=80", use_container_width=True)
        st.write("Møterom der alt bare virker – fra første klikk.")
        
    with st.expander("🛡️ IT-sikkerhet og personvern"):
        st.image("https://images.unsplash.com/photo-1563986768609-322da13575f3?auto=format&fit=crop&w=300&q=80", use_container_width=True)
        st.write("Beskyttelse mot svindel, datatap og cyberangrep.")
        
    with st.expander("💻 Nettsider og programvare"):
        st.image("https://images.unsplash.com/photo-1547658719-da2b51169166?auto=format&fit=crop&w=300&q=80", use_container_width=True)
        st.write("Profesjonelle nettsider og skreddersydd programvare.")
    
    st.divider()
    st.markdown("### 👨‍💻 Utvikler:")
    st.markdown("**Payman Nahavandi**")
    st.markdown("Freelance AI & Backend Engineer")
    st.markdown("[GitHub Profil](https://github.com/paymannahavandi69-dotcom)")

tab1, tab2, tab3 = st.tabs(["🤖 AI-Assistent (RAG)", "📊 Konkurrentanalyse (CrewAI)", "📄 Dokumentanalyse (OCR)"])

with tab1:
    col_title, col_clear = st.columns([4, 1])
    with col_title:
        st.header("AI-Assistent")
        st.write("Spør meg om hva som helst om Trygg Nett og våre tjenester.")
    with col_clear:
        if st.button("🗑️ Tøm chat"):
            st.session_state.meldinger = []
            st.rerun()
    
    if "meldinger" not in st.session_state:
        st.session_state.meldinger = []

    for melding in st.session_state.meldinger:
        with st.chat_message(melding["rolle"]):
            st.markdown(melding["innhold"])

    st.write("---")
    st.write("🎙️ **Taleassistent (Stemme):** Ta opp spørsmålet ditt, og klikk på 'Send til AI'.")
    
    audio_value = st.audio_input("Ta opp en melding")
    
    if audio_value:
        if st.button("🚀 Send lyd til AI"):
            with st.spinner("Transkriberer lyd og tenker..."):
                try:
                    files = {"file": ("audio.wav", audio_value.getvalue(), "audio/wav")}
                    trans_response = requests.post("http://127.0.0.1:8000/api/transcribe", files=files, timeout=60)
                    
                    if trans_response.status_code == 200:
                        trans_data = trans_response.json()
                        if "text" in trans_data:
                            bruker_input = trans_data['text']
                            st.success(f"Transkribert: '{bruker_input}'")
                            
                            st.session_state.meldinger.append({"rolle": "user", "innhold": bruker_input})
                            with st.chat_message("user"):
                                st.markdown(bruker_input)
                            with st.chat_message("assistant"):
                                response = requests.post("http://127.0.0.1:8000/api/chat", json={"melding": bruker_input}, timeout=60)
                                response_data = response.json()
                                if "svar" in response_data:
                                    svar = response_data["svar"]
                                    st.markdown(svar)
                                    st.session_state.meldinger.append({"rolle": "assistant", "innhold": svar})
                                else:
                                    st.error(response_data.get("error", "Ukjent feil"))
                        elif "error" in trans_data:
                            st.error(f"Server feil: {trans_data['error']}")
                    else:
                        st.error(f"HTTP Feil: {trans_response.status_code}")
                except Exception as e:
                    st.error(f"Feil ved tilkobling: {e}")

    st.write("---")
    bruker_input_text = st.chat_input("Skriv din melding her...")

    if bruker_input_text:
        st.session_state.meldinger.append({"rolle": "user", "innhold": bruker_input_text})
        with st.chat_message("user"):
            st.markdown(bruker_input_text)
        with st.chat_message("assistant"):
            with st.spinner("Tenker..."):
                try:
                    response = requests.post("http://127.0.0.1:8000/api/chat", json={"melding": bruker_input_text}, timeout=60)
                    response_data = response.json()
                    if "svar" in response_data:
                        svar = response_data["svar"]
                        st.markdown(svar)
                        st.session_state.meldinger.append({"role": "assistant", "innhold": svar})
                    elif "error" in response_data:
                        st.error(response_data["error"]) 
                    else:
                        st.error("Ukjent feil oppstod.")
                except Exception as e:
                    st.error(f"Feil ved tilkobling: {e}")

with tab2:
    st.header("Konkurrentanalyse")
    
    col_btn1, col_btn2 = st.columns([1, 1])
    with col_btn1:
        if st.button("📊 Generer Ny Rapport"):
            with st.spinner("CrewAI jobber... Dette kan ta noen minutter."):
                try:
                    response = requests.post("http://127.0.0.1:8000/api/generate-report", timeout=600)
                    if response.status_code == 200:
                        data = response.json()
                        if "rapport" in data:
                            st.session_state.generert_rapport = data["rapport"]
                            st.success("Ny rapport generert og lagret!")
                        else:
                            st.error(f"Feil fra backend: {data.get('error')}")
                except Exception as e:
                    st.error(f"Feil ved tilkobling: {e}")
                    
    with col_btn2:
        if st.button("🔄 Oppdater Historikk"):
            try:
                response = requests.get("http://127.0.0.1:8000/api/reports/history", timeout=10)
                if response.status_code == 200:
                    st.session_state.historikk = response.json()
                    st.success("Historikk oppdatert!")
                else:
                    st.error("Kunne ikke hente historikk.")
            except Exception as e:
                st.error(f"Feil: {e}")

    if "generert_rapport" in st.session_state:
        st.markdown("---")
        st.subheader("Siste Rapport:")
        st.markdown(st.session_state.generert_rapport.replace("<br>", "\n"))
        
        if st.button("🔊 Hør på den siste rapporten"):
            with st.spinner("Genererer lyd..."):
                try:
                    audio_response = requests.post(
                        "http://127.0.0.1:8000/api/generate-audio",
                        json={"text": st.session_state.generert_rapport[:1000]},
                        timeout=30
                    )
                    if audio_response.status_code == 200:
                        st.audio(audio_response.content, format="audio/mp3")
                except Exception as e:
                    st.error(f"Feil: {e}")

    if "historikk" in st.session_state:
        st.markdown("---")
        st.subheader("📚 Rapportarkiv")
        for report in st.session_state.historikk:
            with st.expander(f"Rapport ID: {report['id']} - {report['created_at']}"):
                st.markdown(report['content'].replace("<br>", "\n"))

with tab3:
    st.header("📄 Dokumentanalyse (OCR)")
    st.write("Last opp et bilde av et dokument eller en faktura, så trekker AI-en ut teksten for deg.")
    
    uploaded_file = st.file_uploader("Velg et bilde (JPG eller PNG)", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        st.image(uploaded_file, caption="Opplastet bilde", use_container_width=True)
        
        if st.button("🔍 Analyser Bilde"):
            with st.spinner("AI analyserer bildet..."):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                    response = requests.post("http://127.0.0.1:8000/api/ocr", files=files, timeout=60)
                    
                    if response.status_code == 200:
                        data = response.json()
                        if "text" in data:
                            st.success("Tekst hentet ut:")
                            st.text_area("Resultat:", data["text"], height=300)
                        else:
                            st.error(f"Feil: {data.get('error')}")
                except Exception as e:
                    st.error(f"Feil ved tilkobling: {e}")

footer_html = """
<div class="custom-footer">
    <p>© 2026 Trygg Nett AS. Utviklet av <a href="https://github.com/paymannahavandi69-dotcom" target="_blank">Payman Nahavandi</a>.</p>
    <p style="font-size: 12px; margin-top: 5px;">Powered by Streamlit, FastAPI & Groq AI</p>
</div>
"""
st.markdown(footer_html, unsafe_allow_html=True)
