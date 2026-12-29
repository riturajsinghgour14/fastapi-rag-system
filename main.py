from dotenv import load_dotenv  #implecity os lata hai  root file jaha pe run kare ha
from fastapi import FastAPI  # using Backend
from pydantic import BaseModel, Field # basmodel 


from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableParallel

load_dotenv()

#FastApi Object
app=FastAPI(
    title="simple rag with fastapi",
    description="basic pdf rag pipleline exposed via rest api"
)

class QueryRequest(BaseModel):
    question:str=Field(...,min_length=2, description="user query")   # ... mins using reuired fields

class AnswerResponse(BaseModel):
    status:str
    result:str

PDF_path="data/sample.pdf"

loader=PyMuPDFLoader(PDF_path)
docs=loader.load()

splitter=RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks=splitter.split_documents(docs)
embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vectorstore=InMemoryVectorStore.from_documents(chunks, embedding=embeddings)

retriever=vectorstore.as_retriever(search_kwargs={"k":2})

#create model
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.3
)
parser=StrOutputParser()


#function create formate
def format_docs(docs):
    return "\n\n".join(
        doc.page_content for doc in docs  # for doc in docs janretar
    )

#Prompting
prompt = ChatPromptTemplate.from_messages([
    ("system", "Generate response based on the given context only."),
    ("human", "Context: {context}\n\nQuestion: {question}")
])

#RAG Chain  retriever
rag_chain={"question":RunnablePassthrough(),
           "context":retriever|format_docs
           }|prompt|model|parser

# query=input("Input your query")


# response=rag_chain.invoke(query)

# print(response)

#end point resgiter
@app.post("/ask", response_model=AnswerResponse)
def ask_question(request: QueryRequest):

    response = rag_chain.invoke(request.question)

    return AnswerResponse(status="success",result=response )