# 🛡️ Trygg Nett AI-Assistent

An advanced, full-stack AI dashboard developed for **Trygg Nett** (a Norwegian IT company). This system serves as a live showcase of modern AI engineering, combining Retrieval-Augmented Generation (RAG), Multi-Agent systems, Computer Vision, and Voice AI into a single, secure, and modern web interface.

## 🚀 Key Features

*   🤖 **AI Customer Support (RAG):** An intelligent chatbot trained on Trygg Nett's specific services and information. It uses LangChain, ChromaDB (Vector DB), HuggingFace Embeddings, and Groq API to provide accurate, context-aware answers.
*   📊 **Automated Competitor Analysis (CrewAI):** A multi-agent team (Researcher + Writer) that autonomously searches the web, analyzes competitors' pricing and services, and generates a strategic daily report in Norwegian.
*   📄 **Document Analysis (OCR):** Users can upload images of invoices or documents, and the system uses Groq's Vision model to extract text instantly.
*   🔊 **Voice AI (TTS):** Converts text reports into high-quality Norwegian audio using Edge-TTS, allowing users to listen to insights on the go.
*   🎙️ **Voice Input (STT):** Users can speak directly to the AI assistant using their microphone. The system uses Groq's Whisper model to transcribe speech to text in real-time, enabling a seamless hands-free experience.
*   🛡️ **AI Security (Guardrails):** Implements prompt injection protection to ensure the AI only responds to safe and authorized queries.
*   🔐 **Authentication (JWT):** Secure backend authentication using OAuth2 and JWT (Disabled for the public demo to allow easy access).

## 🛠️ Tech Stack

*   **Backend:** Python, FastAPI, Uvicorn
*   **Frontend:** Streamlit (Custom Dark Theme UI)
*   **AI & LLM:** LangChain, CrewAI, Groq API (`gpt-oss-20b`, `llama-3.2-11b-vision-preview`)
*   **Vector Database:** ChromaDB
*   **Web Scraping:** DuckDuckGo Search, BeautifulSoup4
*   **Database:** SQLite, SQLAlchemy
*   **Voice:** Edge-TTS
*   **Deployment:** Streamlit Community Cloud (Monolithic Architecture)

## ⚙️ Local Setup

1. Clone the repository:
git clone https://github.com/paymannahavandi69-dotcom/Trygg-Nett-Website.git
cd Trygg-Nett-Website

2. Create a virtual environment and install dependencies:
python -m venv venv
source venv/bin/activate  (On Windows use: .\venv\Scripts\activate)
pip install -r requirements.txt

3. Set up environment variables:
Create a `.env` file in the root directory and add your Groq API key:
GROQ_API_KEY=your_groq_api_key_here
SECRET_KEY=your_secret_key_here

4. Run the application:
streamlit run frontend/app.py

## 👨‍💻 Developer

**Payman Nahavandi**
*   GitHub Profile: https://github.com/paymannahavandi69-dotcom
*   Freelance AI & Backend Engineer
