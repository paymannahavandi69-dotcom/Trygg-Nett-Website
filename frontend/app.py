import streamlit as st
import requests

st.set_page_config(page_title="Trygg Nett AI", page_icon="🛡️", layout="wide")

custom_css = """
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stButton>button {
        background-color: #004c9e;
        color: white;
        border-radius: 8px;
        padding: 10px 24px;
        font-weight: bold;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background-color: #003366;
        transform: scale(1.02);
    }
    h1, h2, h3 { color: #003366; }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

if "token" not in st.session_state:
    st.session_state.token = None

if st.session_state.token is None:
    st.title("🔐 Logg inn på Trygg Nett")
    st.write("Vennligst logg inn for å få tilgang til AI-assistenten og konkurrentanalysen.")
    
    with st.form("login_form"):
        username = st.text_input("Brukernavn")
        password = st.text_input("Passord", type="password")
        submit_button = st.form_submit_button("Logg inn")
        
        if submit_button:
            try:
                response = requests.post("http://127.0.0.1:8000/api/login", data={"username": username, "password": password}, timeout=10)
                if response.status_code == 200:
                    st.session_state.token = response.json()["access_token"]
                    st.success("Innlogging vellykket!")
                    st.rerun()
                else:
                    st.error("Feil brukernavn eller passord.")
            except Exception as e:
                st.error(f"Kunne ikke koble til serveren: {e}")
    st.stop()

with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2885/2885292.png", width=80)
    st.title("Trygg Nett AI")
    st.markdown("---")
    st.markdown("### Utvikler:")
    st.markdown("**Payman**")
    st.markdown("Python | AI | Backend")
    st.markdown("[GitHub Profil](https://github.com/paymannahavandi69-dotcom)")
    st.markdown("---")
    if st.button("Logg ut"):
        st.session_state.token = None
        st.rerun()

tab1, tab2, tab3 = st.tabs(["🤖 AI-Assistent (RAG)", "📊 Daglig Konkurrentanalyse (CrewAI)", "📄 Dokumentanalyse (OCR)"])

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
        if st.button("Generer Ny Rapport"):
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

    with col2:
        st.subheader("📚 Rapportarkiv")
        st.write("Tidligere genererte rapporter.")
        
        if st.button("Oppdater Historikk"):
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
        
        if st.button("Analyser Bilde"):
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
