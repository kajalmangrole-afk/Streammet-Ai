import chromadb

from sentence_transformers import SentenceTransformer

# =========================
# CHROMADB CLIENT
# =========================

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="meeting_transcripts"
)

# =========================
# EMBEDDING MODEL
# =========================

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# =========================
# STORE TRANSCRIPT
# =========================

def store_transcript(
    transcript,
    meeting_id="meeting_001"
):

    # GENERATE EMBEDDING
    embedding = embedding_model.encode(
        transcript
    ).tolist()

    # UNIQUE DOCUMENT ID
    doc_id = f"{meeting_id}_{hash(transcript)}"

    # STORE IN CHROMADB
    collection.add(
        documents=[transcript],

        embeddings=[embedding],

        ids=[doc_id],

        metadatas=[
            {
                "meeting_id": meeting_id
            }
        ]
    )

    print("Transcript stored in ChromaDB")