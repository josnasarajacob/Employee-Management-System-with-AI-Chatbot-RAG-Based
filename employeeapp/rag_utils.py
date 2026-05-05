import os

from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# -----------------------
# LOAD DOCUMENTS
# -----------------------
import os
from django.conf import settings

def load_documents():
    folder_path = os.path.join(settings.BASE_DIR, "employeeapp", "rag_data")

    if not os.path.exists(folder_path):
        raise Exception(f"rag_data folder not found at {folder_path}")

    texts = []

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                texts.append(f.read())

    if not texts:
        raise Exception("No documents found in rag_data")

    return texts


# -----------------------
# SPLIT TEXT (SMALL CHUNKS = BETTER)
# -----------------------
def split_text(documents):
    splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=500,     # 🔥 smaller = better accuracy
        chunk_overlap=50
    )
    return splitter.create_documents(documents)


# -----------------------
# CREATE EMBEDDINGS
# -----------------------
def create_embeddings(chunks):
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    return embedding_model, chunks


# -----------------------
# CREATE VECTOR STORE
# -----------------------
def create_vector_store(chunks, embedding_model):
    vector_store = FAISS.from_documents(chunks, embedding_model)
    return vector_store


# -----------------------
# CREATE VECTOR DB (COMBINED)
# -----------------------
def create_vector_db():
    try:
        print("Loading documents...")  # 👈 add this
        docs = load_documents()

        print("Splitting text...")  # 👈
        chunks = split_text(docs)

        print("Creating embeddings...")  # 👈
        embedding_model, chunks = create_embeddings(chunks)

        print("Building FAISS...")  # 👈
        vector_store = create_vector_store(chunks, embedding_model)

        print("Vector DB ready ✅")  # 👈

        return vector_store

    except Exception as e:
        print("VECTOR DB ERROR:", e)
        return None


# -----------------------
# LOAD ONCE (IMPORTANT)
# -----------------------
vector_db = create_vector_db()


# -----------------------
# QUERY RAG
# -----------------------
import re

def query_rag(query):
    if vector_db is None:
        return "Knowledge system is temporarily unavailable."

    query = query.lower().strip()

    # 🔥 1. Reject very short or meaningless queries
    if len(query) < 3:
        return "Please enter a valid query."

    # 🔥 2. Reject random characters (like hhh, aaa, xyz)
    if not re.search(r"[aeiou]", query):   # no vowels → likely nonsense
        return "Please enter a meaningful query."

    # 🔥 3. Handle vague queries
    vague_queries = ["company", "policy", "rules"]

    if query in vague_queries:
        return "Please be more specific (e.g., attendance policy, leave policy, company rules)."

    try:
        docs = vector_db.similarity_search(query, k=3)

        if not docs:
            return "Sorry, no relevant information found."

        best_doc = docs[0]

        lines = []

        for line in best_doc.page_content.split("\n"):
            clean = line.strip()

            if clean:
                if clean.startswith("Q:"):
                    continue
                if clean.startswith("A:"):
                    clean = clean[2:].strip()

                lines.append(clean)

        if not lines:
            return "Sorry, no relevant information found."

        unique_lines = list(dict.fromkeys(lines))

        result = "<b>Answer:</b><br><br>"

        for line in unique_lines:
            result += f"• {line}<br>"

        return result

    except Exception as e:
        print("RAG QUERY ERROR:", e)
        return "Knowledge system is temporarily unavailable."