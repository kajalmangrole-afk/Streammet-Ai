import chromadb

from sentence_transformers import SentenceTransformer

# =========================
# CHROMADB CLIENT
# =========================

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    name="meeting_transcripts"
)

# =========================
# EMBEDDING MODEL
# =========================

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# =========================
# SEARCH FUNCTION
# =========================

def search_meetings(query):

    # GENERATE QUERY EMBEDDING
    query_embedding = embedding_model.encode(
        query
    ).tolist()

    # SEARCH CHROMADB
    results = collection.query(
        query_embeddings=[query_embedding],

        n_results=3
    )

    return results