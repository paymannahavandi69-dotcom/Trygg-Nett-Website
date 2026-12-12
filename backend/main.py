from fastapi import FastAPI, HTTPException, status, File, UploadFile, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from langchain_groq import ChatGroq
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage
from fastapi.responses import Response
import edge_tts
import os
import base64
import io
from dotenv import load_dotenv
from groq import Groq

from agents.crew_setup import get_new_crew
from backend.database import SessionLocal, Report
from utils.guardrails import is_prompt_safe

load_dotenv()

app = FastAPI(title="Trygg Nett API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def setup_rag():
    loader = TextLoader("data/trygg_nett_info.txt", encoding="utf-8")
    docs = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    splits = text_splitter.split_documents(docs)
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = Chroma.from_documents(documents=splits, embedding=embeddings)
    return vectorstore.as_retriever()

retriever = setup_rag()

class ChatRequest(BaseModel):
    melding: str

class AudioRequest(BaseModel):
    text: str

@app.post("/api/generate-report")
def generate_report(db: Session = Depends(get_db)):
    try:
        fresh_crew = get_new_crew()
        result = fresh_crew.kickoff()
        new_report = Report(content=str(result))
        db.add(new_report)
        db.commit()
        db.refresh(new_report)
        return {"rapport": str(result)}
    except Exception as e:
        return {"error": str(e)}

@app.get("/api/reports/history")
def get_report_history(db: Session = Depends(get_db)):
    reports = db.query(Report).order_by(Report.created_at.desc()).all()
    return [{"id": r.id, "content": r.content, "created_at": r.created_at.strftime("%Y-%m-%d %H:%M")} for r in reports]

@app.post("/api/generate-audio")
async def generate_audio(request: AudioRequest):
    try:
        voice = "nb-NO-PernilleNeural"
        communicate = edge_tts.Communicate(request.text, voice)
        
        audio_data = io.BytesIO()
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_data.write(chunk["data"])
                
        audio_data.seek(0)
        return Response(content=audio_data.read(), media_type="audio/mpeg")
    except Exception as e:
        return {"error": str(e)}

@app.post("/api/chat")
def chat_with_ai(request: ChatRequest):
    try:
        if not is_prompt_safe(request.melding):
            return {"error": "Sikkerhetsvarsel: Meldingen din inneholder uautoriserte instruksjoner og ble blokkert."}

        llm = ChatGroq(temperature=0.1, model_name="openai/gpt-oss-20b", api_key=os.getenv("GROQ_API_KEY"))
        
        template = """Du er en hjelpsom AI-assistent for Trygg Nett. 
Du skal svare på spørsmål om bedriften, alle tjenestene de tilbyr, og utvikleren av dette systemet.
Bruk følgende kontekst for å svare:
{context}

Spørsmål: {question}
"""
        prompt = ChatPromptTemplate.from_template(template)
        rag_chain = ({"context": retriever, "question": RunnablePassthrough()} | prompt | llm | StrOutputParser())
        response = rag_chain.invoke(request.melding)
        return {"svar": response}
    except Exception as e:
        return {"error": str(e)}

@app.post("/api/ocr")
async def ocr_image(file: UploadFile = File(...)):
    try:
        content = await file.read()
        base64_image = base64.b64encode(content).decode('utf-8')
        
        llm = ChatGroq(
            temperature=0.1,
            model_name="llama-3.2-11b-vision-preview",
            api_key=os.getenv("GROQ_API_KEY")
        )
        
        message = HumanMessage(
            content=[
                {"type": "text", "text": "Extract all text from this image clearly. Keep the original language (Norwegian if it is). Do not add extra commentary."},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
            ]
        )
        
        response = llm.invoke([message])
        return {"text": response.content}
    except Exception as e:
        return {"error": str(e)}

@app.post("/api/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    try:
        client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        audio_content = await file.read()
        
        if len(audio_content) == 0:
            return {"error": "Filen er tom (Empty file)"}

        transcription = client.audio.transcriptions.create(
            file=(file.filename, audio_content),
            model="whisper-large-v3",
            response_format="text"
        )
        
        return {"text": transcription}
    except Exception as e:
        return {"error": f"Groq Error: {str(e)}"}
