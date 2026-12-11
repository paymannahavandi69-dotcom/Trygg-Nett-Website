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

st.set_page_config(page_title="Trygg Nett AI Panel", page_icon="🛡️", layout="wide")

custom_css = """
<style>
    .stApp {
        background: linear-gradient(135deg, #0b0f19 0%, #1a2332 100%);
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    [data-testid="stSidebar"] {
        background-color: #0f172a !important;
        border-right: 1px solid rgba(255,255,255,0.1);
    }

    [data-testid="stSidebar"] [data-testid="stExpander"] {
        background-color: #1e293b !important;
        border: 1px solid #334155 !important;
        border-radius: 10px !important;
        margin-bottom: 10px;
    }
    
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3, 
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] summary {
        color: #f8fafc !important;
    }

    h1, h2, h3 {
        color: #f8fafc !important;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(255,255,255,0.05);
        border-radius: 10px;
        padding: 10px 20px;
        border: 1px solid rgba(255,255,255,0.1);
    }
    .stTabs [data-baseweb="tab"] p {
        color: #f8fafc !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: rgba(59, 130, 246, 0.2) !important;
        border: 1px solid #3b82f6 !important;
    }

    .stButton>button, div[data-testid="stForm"] button {
        background: linear-gradient(90deg, #3b82f6 0%, #8b5cf6 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px;
        padding: 10px 24px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.3);
    }
    
    .stButton>button:hover, div[data-testid="stForm"] button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(139, 92, 246, 0.5);
        color: white !important;
    }
    
    textarea, .stChatInput textarea {
        background-color: #1e293b !important;
        border: 1px solid #334155 !important;
        color: #f8fafc !important;
        -webkit-text-fill-color: #f8fafc !important;
        border-radius: 10px !important;
    }

    [data-testid="stChatMessage"] {
        background-color: #1e293b !important;
        border: 1px solid #334155 !important;
        border-radius: 15px !important;
    }
    
    [data-testid="stAlert"] {
        background-color: #1e293b !important;
        border: 1px solid #334155 !important;
        color: #f8fafc !important;
    }
    
    .stTextInput label, .stTextArea label, .stFileUploader label {
        color: #f8fafc !important;
    }

    .white-box {
        background-color: #ffffff !important;
        color: #000000 !important;
        padding: 20px;
        border-radius: 10px;
        margin-top: 10px;
    }
    .white-box p, .white-box li, .white-box span, .white-box h1, .white-box h2, .white-box h3 {
        color: #000000 !important;
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

with st.sidebar:
    st.markdown("<h2 style='text-align: center;'>Trygg Nett AI</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 0.9rem;'>Advanced AI System</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("### 🏢 Om Trygg Nett")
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
    
    st.markdown("---")
    st.markdown("### 👨‍💻 Utvikler:")
    st.markdown("**Payman Nahavandi**")
    st.markdown("[GitHub Profil](https://github.com/paymannahavandi69-dotcom)")

st.markdown("<h1 style='text-align: left; margin-bottom: 30px;'>Velkommen til Trygg Nett AI! 👋</h1>", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["🤖 AI-Assistent (RAG)", "📊 Konkurrentanalyse (CrewAI)", "📄 Dokumentanalyse (OCR)"])

with tab1:
    st.markdown("<h2 style='color: #f8fafc !important;'>AI-Assistent</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #f8fafc !important;'>Spør meg om hva som helst om Trygg Nett og våre tjenester.</p>", unsafe_allow_html=True)
    
    if "meldinger" not in st.session_state:
        st.session_state.meldinger = []

    for melding in st.session_state.meldinger:
        with st.chat_message(melding["rolle"]):
            st.markdown(f"<div style='color: #f8fafc !important;'>{melding['innhold']}</div>", unsafe_allow_html=True)

    bruker_input = st.chat_input("Skriv din melding her...")

    if bruker_input:
        st.session_state.meldinger.append({"rolle": "user", "innhold": bruker_input})
        with st.chat_message("user"):
            st.markdown(f"<div style='color: #f8fafc !important;'>{bruker_input}</div>", unsafe_allow_html=True)
        with st.chat_message("assistant"):
            with st.spinner("Tenker..."):
                try:
                    response = requests.post("http://127.0.0.1:8000/api/chat", json={"melding": bruker_input}, timeout=60)
                    response_data = response.json()
                    if "svar" in response_data:
                        svar = response_data["svar"]
                        st.markdown(f"<div style='color: #f8fafc !important;'>{svar}</div>", unsafe_allow_html=True)
                        st.session_state.meldinger.append({"rolle": "assistant", "innhold": svar})
                    elif "error" in response_data:
                        st.error(response_data["error"]) 
                    else:
                        st.error("Ukjent feil oppstod.")
                except Exception as e:
                    st.error(f"Feil ved tilkobling: {e}")

with tab2:
    st.markdown("<h2 style='color: #f8fafc !important;'>Konkurrentanalyse</h2>", unsafe_allow_html=True)
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("<h3 style='color: #f8fafc !important;'>Ny Rapport</h3>", unsafe_allow_html=True)
        st.markdown("<p style='color: #f8fafc !important;'>Generer en profesjonell rapport om konkurrentene.</p>", unsafe_allow_html=True)
        if st.button("Generer Ny Rapport", use_container_width=True):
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
                except requests.exceptions.Timeout:
                    st.error("Forespørselen tok for lang tid.")
                except Exception as e:
                    st.error(f"Feil ved tilkobling: {e}")

        if "generert_rapport" in st.session_state:
            st.markdown("---")
            st.markdown("<h3 style='color: #f8fafc !important;'>Siste Rapport:</h3>", unsafe_allow_html=True)
            rapport_tekst = st.session_state.generert_rapport.replace("<br>", "\n")
            st.markdown(f"<div class='white-box'>{rapport_tekst}</div>", unsafe_allow_html=True)
            
            if st.button("🔊 Hør på den siste rapporten", use_container_width=True):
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

    with col2:
        st.markdown("<h3 style='color: #f8fafc !important;'>📚 Rapportarkiv</h3>", unsafe_allow_html=True)
        st.markdown("<p style='color: #f8fafc !important;'>Tidligere genererte rapporter.</p>", unsafe_allow_html=True)
        
        if st.button("Oppdater Historikk", use_container_width=True):
            try:
                response = requests.get("http://127.0.0.1:8000/api/reports/history", timeout=10)
                if response.status_code == 200:
                    st.session_state.historikk = response.json()
                else:
                    st.error("Kunne ikke hente historikk.")
            except Exception as e:
                st.error(f"Feil: {e}")

        if "historikk" in st.session_state:
            for report in st.session_state.historikk:
                with st.expander(f"Rapport ID: {report['id']} - {report['created_at']}"):
                    hist_tekst = report['content'].replace("<br>", "\n")
                    st.markdown(f"<div class='white-box'>{hist_tekst}</div>", unsafe_allow_html=True)

with tab3:
    st.markdown("<h2 style='color: #f8fafc !important;'>📄 Dokumentanalyse (OCR)</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #f8fafc !important;'>Last opp et bilde av et dokument eller en faktura, så trekker AI-en ut teksten for deg.</p>", unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("Velg et bilde (JPG eller PNG)", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        st.image(uploaded_file, caption="Opplastet bilde", use_container_width=True)
        
        if st.button("Analyser Bilde", use_container_width=True):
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
