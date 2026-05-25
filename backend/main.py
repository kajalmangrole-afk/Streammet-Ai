from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import whisper
import tempfile
import os
import traceback

# Kafka Producer
from producer import send_transcript

# Retriever
from retriever import search_meetings

# RAG Processor
from rag_processor import ask_meeting_question

# =========================
# FASTAPI APP
# =========================

app = FastAPI()

# =========================
# LOAD WHISPER MODEL
# =========================

print("Loading Whisper model...")

model = whisper.load_model("small")

print("Whisper model loaded!")

# =========================
# ENABLE CORS
# =========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# REQUEST MODELS
# =========================

class QueryRequest(BaseModel):
    query: str

# =========================
# HEALTH CHECK API
# =========================

@app.get("/")
def home():

    return {
        "message": "Backend Running"
    }

# =========================
# VECTOR SEARCH API
# =========================

@app.post("/search")
def search(request: QueryRequest):

    try:

        query = request.query

        print(f"\n Search Query: {query}")

        results = search_meetings(query)

        return {
            "success": True,
            "query": query,
            "results": results
        }

    except Exception as e:

        print("Search Error:", str(e))

        return {
            "success": False,
            "error": str(e)
        }

# =========================
# RAG QUESTION ANSWERING API
# =========================

@app.post("/ask")
def ask(request: QueryRequest):

    try:

        query = request.query

        print(f"\n User Question: {query}")

        answer = ask_meeting_question(query)

        return {
            "success": True,
            "query": query,
            "answer": answer
        }

    except Exception as e:

        print(" RAG API Error:", str(e))

        return {
            "success": False,
            "error": str(e)
        }

# =========================
# WEBSOCKET AUDIO ENDPOINT
# =========================

@app.websocket("/ws/audio")
async def websocket_endpoint(websocket: WebSocket):

    # ACCEPT CONNECTION
    await websocket.accept()

    print("Client connected")

    try:

        while True:

            # =========================
            # RECEIVE AUDIO
            # =========================

            data = await websocket.receive_bytes()

            print(
                f" Audio chunk received: "
                f"{len(data)} bytes"
            )

            temp_audio_path = None

            try:

                # =========================
                # SAVE TEMP AUDIO FILE
                # =========================

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".webm"
                ) as temp_audio:

                    temp_audio.write(data)

                    temp_audio_path = temp_audio.name

                print("📁 Temporary audio file saved")

                # =========================
                # TRANSCRIBE AUDIO
                # =========================

                result = model.transcribe(
                    temp_audio_path,
                    fp16=False,
                    language="en",
                    temperature=0,
                    best_of=5,
                    beam_size=5
                )

                transcript = result["text"].strip()

                # =========================
                # EMPTY TRANSCRIPT CHECK
                # =========================

                if not transcript:

                    print("⚠ Empty transcript")

                    await websocket.send_text(
                        "No speech detected"
                    )

                    continue

                print("\n📝 Transcript:")

                print(transcript)

                # =========================
                # SEND TO KAFKA
                # =========================

                try:

                    send_transcript(transcript)

                    print(
                        "✅ Transcript pushed to Kafka"
                    )

                except Exception as kafka_error:

                    print(
                        " Kafka Error:",
                        str(kafka_error)
                    )

                # =========================
                # SEND TO FRONTEND
                # =========================

                await websocket.send_text(
                    transcript
                )

                print(
                    " Transcript sent to frontend"
                )

            except Exception as transcription_error:

                print(" Transcription Error")

                traceback.print_exc()

                await websocket.send_text(
                    f"Error processing audio: "
                    f"{str(transcription_error)}"
                )

            finally:

                # =========================
                # DELETE TEMP FILE
                # =========================

                if (
                    temp_audio_path
                    and os.path.exists(temp_audio_path)
                ):

                    os.remove(temp_audio_path)

                    print(
                        "Temporary file deleted"
                    )

    except WebSocketDisconnect:

        print("Client disconnected")

    except Exception:

        print(" WebSocket Error")

        traceback.print_exc()

    finally:

        print(" WebSocket connection closed")