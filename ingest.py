from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os

load_dotenv()




embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)

 
PDF_PATH = r"C:\Users\SAQIB ZAHEER\Downloads\Web_search_RAG_both\Saqib_Zaheer_CV (1).pdf"  
DB_PATH = "./chroma_db"

# 1. Load PDF
loader = PyPDFLoader(PDF_PATH)

documents = loader.load()

print(f"Loaded {len(documents)} pages")

# 2. Split documents into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = text_splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks")

# 3. Create embeddings and store in ChromaDB
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=DB_PATH,
    

)

print("PDF successfully embedded and stored!")