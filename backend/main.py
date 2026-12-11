from fastapi import FastAPI, Depends, HTTPException, status, File, UploadFile
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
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
from fastapi.responses import StreamingResponse
import edge_tts
import os
import base64
from dotenv import load_dotenv

from agents.crew_setup import get_new_crew
from backend.database import SessionLocal, User, Report
from utils.auth import get_password_hash, verify_password, create_access_token
from utils.guardrails import is_prompt_safe

load_dotenv()

app = FastAPI(title="Trygg Nett API")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/login")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_default_user():
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.username == "admin").first()
        if not user:
            hashed_pw = get_password_hash("1234")
            new_user = User(username="admin", hashed_password=hashed_pw)
            db.add(new_user)
            db.commit()
    finally:
        db.close()

create_default_user()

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

class UserCreate(BaseModel):
    username: str
    password: str

@app.post("/api/register")
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Brukernavnet er allerede registrert")
    hashed_pw = get_password_hash(user.password)
    new_user = User(username=user.username, hashed_password=hashed_pw)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"melding": "Brukeren ble opprettet"}

@app.post("/api/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Feil brukernavn eller passord")
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/generate-report")
def generate_report(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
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
def get_report_history(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    reports = db.query(Report).order_by(Report.created_at.desc()).all()
    return [{"id": r.id, "content": r.content, "created_at": r.created_at.strftime("%Y-%m-%d %H:%M")} for r in reports]

@app.post("/api/generate-audio")
async def generate_audio(request: AudioRequest):
    try:
        voice = "nb-NO-PernilleNeural"
        communicate = edge_tts.Communicate(request.text, voice)
        async def stream_audio():
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    yield chunk["data"]
        return StreamingResponse(stream_audio(), media_type="audio/mpeg")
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
async def ocr_image(file: UploadFile = File(...), token: str = Depends(oauth2_scheme)):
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
