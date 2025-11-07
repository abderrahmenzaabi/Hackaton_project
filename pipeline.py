from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

CHROMA_PATH = "chroma_store"

embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

def add_to_chroma(data_list):
    """
    data_list: list of dicts
    Example:
    [
        {"id": "teacher_1", "text": "Dr. Ali teaches AI at ENSI."},
        {"id": "teacher_2", "text": "Mme. Mariem is a math professor."}
    ]
    """
    texts = [d["text"] for d in data_list]
    metadatas = [{"id": d["id"]} for d in data_list]

    db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)
    db.add_texts(texts=texts, metadatas=metadatas)
    db.persist()
    print("✅ Data added to Chroma and persisted.")

def search(query, k=1):
    db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)
    results = db.similarity_search(query, k=k)
    return results

if __name__ == "__main__":
    sample_data = [
        {"id": "teacher_1", "text": "Dr. Ali teaches AI at ENSI."},
        {"id": "teacher_2", "text": "Mme. Mariem teaches mathematics at ENSI."}
    ]
    add_to_chroma(sample_data)
