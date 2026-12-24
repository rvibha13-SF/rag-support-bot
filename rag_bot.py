# 1. Load the key and tools
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()

# 2. Read the facts from the file
with open("facts.txt", encoding="utf-8") as f:
    facts = [line.strip() for line in f if line.strip()]

# 3. Turn facts into embeddings and store them in Chroma
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
db = Chroma.from_texts(facts, embeddings)

# 4. Find the 2 closest facts
question = "When can I reach the billing department?"
results = db.similarity_search(question, k=2)
context = "\n".join(doc.page_content for doc in results)
print("Question:", question)
print("Retrieved:\n" + context)

# 5. Build the prompt
prompt = f"""Use only the context below. If the answer isn't there, say you don't know.

Context:
{context}

Question: {question}"""

# 6. Ask Gemini
llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash")
answer = llm.invoke(prompt)
print("Answer:", answer.text)