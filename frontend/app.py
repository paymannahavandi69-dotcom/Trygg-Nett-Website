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
        color: #e2e8f0;
        font-family: 'Inter', sans-serif;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    p, span, label, div {
        color: #e2e8f0 !important;
    }
    h1, h2, h3, h4 {
        color: #f8fafc !important;
        font-weight: 700 !important;
    }

    [data-testid="stSidebar"] {
        background-color: rgba(15, 23, 42, 0.8) !important;
        backdrop-filter: blur(15px);
        border-right: 1px solid rgba(255,255,255,0.05);
    }
    [data-testid="stSidebar"] * {
        color: #cbd5e1 !important;
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3, [data-testid="stSidebar"] strong {
        color: #f8fafc !important;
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
    
    /* FIXED ALERTS (Success/Error Messages) */
    [data-testid="stAlert"] {
        background-color: rgba(30, 41, 59, 0.9) !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
        color: #f8fafc !important;
    }
    [data-testid="stAlert"] p {
        color: #f8fafc !important;
        font-weight: 500;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(255,255,255,0.03);
        border-radius: 10px;
        padding: 10px 20px;
        border: 1px solid rgba(255,255,255,0.05);
    }
    .stTabs [data-baseweb="tab"] p {
        color: #a0aec0 !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: rgba(59, 130, 246, 0.15) !important;
        border: 1px solid rgba(59, 130, 246, 0.4) !important;
        box-shadow: 0 0 15px rgba(59, 130, 246, 0.1);
    }
    .stTabs [aria-selected="true"] p {
        color: #60a5fa !important;
        font-weight: 600;
    }
    
    input, textarea {
        background-color: #1e293b !important;
        border: 1px solid #334155 !important;
        color: #f8fafc !important;
        -webkit-text-fill-color: #f8fafc !important;
        border-radius: 10px !important;
    }
    input:-webkit-autofill,
    input:-webkit-autofill:hover, 
    input:-webkit-autofill:focus, 
    input:-webkit-autofill:active {
        -webkit-box-shadow: 0 0 0 30px #1e293b inset !important;
        -webkit-text-fill-color: #f8fafc !important;
        transition: background-color 5000s ease-in-out 0s;
    }
    
    div[data-testid="stForm"] {
        background: rgba(30, 41, 59, 0.8) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 20px !important;
        padding: 30px;
    }
    
    [data-testid="stExpander"] {
        background-color: rgba(30, 41, 59, 0.6) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 10px !important;
        margin-bottom: 10px;
    }
    [data-testid="stExpander"] summary {
        font-weight: 600;
    }
    [data-testid="stExpander"] div[role="region"] {
        padding-top: 10px;
    }
    
    [data-testid="stChatMessage"] {
        background-color: rgba(30, 41, 59, 0.5) !important;
        border: 1px solid rgba(255,255,255,0.05) !important;
        border-radius: 15px !important;
    }
    
    .login-container {
        background: rgba(30, 41, 59, 0.5);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 40px;
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
        margin-top: 50px;
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

if "token" not in st.session_state:
    st.session_state.token = None

if st.session_state.token is None:
    col1, col2, col3 = st.columns([1, 1.5, 1])
    with col2:
        st.markdown("<div class='login-container'>", unsafe_allow_html=True)
        st.markdown("<h1 style='text-align: center; font-size: 2.5rem; margin-bottom: 10px;'>🛡️ Trygg Nett</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: #94a3b8; margin-bottom: 30px;'>Logg inn eller opprett en konto</p>", unsafe_allow_html=True)
        
        tab_login, tab_register = st.tabs(["Logg inn", "Registrer deg"])
        
        with tab_login:
            with st.form("login_form"):
                username = st.text_input("Brukernavn", placeholder="Skriv inn brukernavn...")
                password = st.text_input("Passord", type="password", placeholder="Skriv inn passord...")
                submit_button = st.form_submit_button("Logg inn", use_container_width=True)
                
                if submit_button:
                    try:
                        response = requests.post("http://127.0.0.1:8000/api/login", data={"username": username, "password": password}, timeout=10)
                        if response.status_code == 200:
                            st.session_state.token = response.json()["access_token"]
                            st.session_state.username = username
                            st.success("Innlogging vellykket!")
                            st.rerun()
                        else:
                            st.error("Feil brukernavn eller passord.")
                    except Exception as e:
                        st.error(f"Kunne ikke koble til serveren: {e}")
                        
        with tab_register:
            with st.form("register_form"):
                new_username = st.text_input("Nytt brukernavn", placeholder="Velg et brukernavn...")
                new_password = st.text_input("Nytt passord", type="password", placeholder="Velg et passord...")
                register_button = st.form_submit_button("Opprett konto", use_container_width=True)
                
                if register_button:
                    try:
                        response = requests.post("http://127.0.0.1:8000/api/register", json={"username": new_username, "password": new_password}, timeout=10)
                        if response.status_code == 200:
                            st.success("Kontoen ble opprettet! Du kan nå logge inn.")
                        else:
                            st.error(f"Feil: {response.json().get('detail')}")
                    except Exception as e:
                        st.error(f"Kunne ikke koble til serveren: {e}")
                        
        st.markdown("</div>", unsafe_allow_html=True)
    st.stop()

with st.sidebar:
    st.markdown("<h2 style='text-align: center; color: #f8fafc;'>Trygg Nett AI</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #94a3b8; font-size: 0.9rem;'>Advanced AI System</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("### 🏢 Om Trygg Nett")
    st.markdown("Din trygge IT-partner. Vi leverer praktiske og tilpassede tekniske løsninger for små og mellomstore bedrifter i Oslo, Akershus og hele Norge.")
    
    with st.expander("💻 IT-support"):
        st.image("https://images.unsplash.com/photo-1555066931-4365d14bab8c?auto=format&fit=crop&w=300&q=80", use_container_width=True)
        st.write("Rask og løsningsorientert hjelp når teknologien stopper opp. Vi tilbyr både fjernhjelp og besøk på stedet for å sikre at din bedrift ikke mister verdifull tid.")
        
    with st.expander("🌐 Nettverk og server"):
        st.image("https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=300&q=80", use_container_width=True)
        st.write("Stabile nettverk, sterkt Wi-Fi og solid serverdrift. Vi tar ansvar for hele eller deler av IT-driften, slik at du kan fokusere på din kjernevirksomhet.")
        
    with st.expander("📹 Kameraovervåking"):
        st.image("https://images.unsplash.com/photo-1557862921-37829c790f19?auto=format&fit=crop&w=300&q=80", use_container_width=True)
        st.write("Trygghet for lokaler, ansatte og verdier. Vi installerer og konfigurerer sikre og pålitelige overvåkingssystemer tilpasset din bedrifts behov.")
        
    with st.expander("📊 Møteromssystemer"):
        st.image("https://images.unsplash.com/photo-1517048676732-d65bc937f952?auto=format&fit=crop&w=300&q=80", use_container_width=True)
        st.write("Møterom der alt bare virker – fra første klikk. Vi setter opp og konfigurerer lyd, bilde og skjermdeling slik at møtene blir effektive og problemfrie.")
        
    with st.expander("🛡️ IT-sikkerhet og personvern"):
        st.image("https://images.unsplash.com/photo-1563986768609-322da13575f3?auto=format&fit=crop&w=300&q=80", use_container_width=True)
        st.write("Beskyttelse mot svindel, datatap og cyberangrep. Vi hjelper deg med å sikre dataene dine og oppfylle kravene til personvern (GDPR).")
        
    with st.expander("💻 Nettsider og programvare"):
        st.image("https://images.unsplash.com/photo-1547658719-da2b51169166?auto=format&fit=crop&w=300&q=80", use_container_width=True)
        st.write("Profesjonelle nettsider og skreddersydd programvare. Vi utvikler løsninger som er enkle å bruke og som løser dine spesifikke forretningsbehov.")
    
    st.markdown("---")
    st.markdown("### 👨‍💻 Utvikler:")
    st.markdown("**Payman Nahavandi**")
    st.markdown("Python | AI | Backend")
    st.markdown("[GitHub Profil](https://github.com/paymannahavandi69-dotcom)")
    st.markdown("---")
    
    if st.button("Logg ut", use_container_width=True):
        st.session_state.token = None
        st.session_state.username = None
        st.rerun()

user_name = st.session_state.get("username", "Admin")
st.markdown(f"<h1 style='text-align: left; margin-bottom: 30px;'>Velkommen tilbake, {user_name}! 👋</h1>", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["🤖 AI-Assistent (RAG)", "📊 Konkurrentanalyse (CrewAI)", "📄 Dokumentanalyse (OCR)"])

with tab1:
    st.header("AI-Assistent")
    st.write("Spør meg om hva som helst om Trygg Nett og våre tjenester.")
    
    if "meldinger" not in st.session_state:
        st.session_state.meldinger = []

    for melding in st.session_state.meldinger:
        with st.chat_message(melding["rolle"]):
            st.write(melding["innhold"])

    bruker_input = st.chat_input("Skriv din melding her...")

    if bruker_input:
        st.session_state.meldinger.append({"rolle": "user", "innhold": bruker_input})
        with st.chat_message("user"):
            st.write(bruker_input)
        with st.chat_message("assistant"):
            with st.spinner("Tenker..."):
                try:
                    response = requests.post("http://127.0.0.1:8000/api/chat", json={"melding": bruker_input}, timeout=60)
                    response_data = response.json()
                    if "svar" in response_data:
                        st.write(response_data["svar"])
                        st.session_state.meldinger.append({"rolle": "assistant", "innhold": response_data["svar"]})
                    elif "error" in response_data:
                        st.error(response_data["error"]) 
                    else:
                        st.error("Ukjent feil oppstod.")
                except Exception as e:
                    st.error(f"Feil ved tilkobling: {e}")

with tab2:
    st.header("Konkurrentanalyse")
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Ny Rapport")
        st.write("Generer en profesjonell rapport om konkurrentene.")
        if st.button("Generer Ny Rapport", use_container_width=True):
            with st.spinner("CrewAI jobber... Dette kan ta opptil 10 minutter på lokal maskin."):
                try:
                    headers = {"Authorization": f"Bearer {st.session_state.token}"}
                    response = requests.post("http://127.0.0.1:8000/api/generate-report", headers=headers, timeout=600)
                    
                    if response.status_code == 200:
                        data = response.json()
                        if "rapport" in data:
                            st.session_state.generert_rapport = data["rapport"]
                            st.success("Ny rapport generert og lagret!")
                        else:
                            st.error(f"Feil fra backend: {data.get('error')}")
                    elif response.status_code == 401:
                        st.error("Økten din har utløpt. Vennligst logg inn på nytt.")
                        st.session_state.token = None
                        st.rerun()
                except requests.exceptions.Timeout:
                    st.error("Forespørselen tok for lang tid (over 10 minutter).")
                except Exception as e:
                    st.error(f"Feil ved tilkobling: {e}")

        if "generert_rapport" in st.session_state:
            st.markdown("---")
            st.subheader("Siste Rapport:")
            st.markdown(st.session_state.generert_rapport.replace("<br>", "\n"))
            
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
        st.subheader("📚 Rapportarkiv")
        st.write("Tidligere genererte rapporter.")
        
        if st.button("Oppdater Historikk", use_container_width=True):
            try:
                headers = {"Authorization": f"Bearer {st.session_state.token}"}
                response = requests.get("http://127.0.0.1:8000/api/reports/history", headers=headers, timeout=10)
                if response.status_code == 200:
                    st.session_state.historikk = response.json()
                else:
                    st.error("Kunne ikke hente historikk.")
            except Exception as e:
                st.error(f"Feil: {e}")

        if "historikk" in st.session_state:
            for report in st.session_state.historikk:
                with st.expander(f"Rapport ID: {report['id']} - {report['created_at']}"):
                    st.markdown(report['content'].replace("<br>", "\n"))

with tab3:
    st.header("📄 Dokumentanalyse (OCR)")
    st.write("Last opp et bilde av et dokument eller en faktura, så trekker AI-en ut teksten for deg.")
    
    uploaded_file = st.file_uploader("Velg et bilde (JPG eller PNG)", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        st.image(uploaded_file, caption="Opplastet bilde", use_container_width=True)
        
        if st.button("Analyser Bilde", use_container_width=True):
            with st.spinner("AI analyserer bildet..."):
                try:
                    headers = {"Authorization": f"Bearer {st.session_state.token}"}
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                    
                    response = requests.post("http://127.0.0.1:8000/api/ocr", headers=headers, files=files, timeout=60)
                    
                    if response.status_code == 200:
                        data = response.json()
                        if "text" in data:
                            st.success("Tekst hentet ut:")
                            st.text_area("Resultat:", data["text"], height=300)
                        else:
                            st.error(f"Feil: {data.get('error')}")
                except Exception as e:
                    st.error(f"Feil ved tilkobling: {e}")
