# this is my complete RAG-PDF chatbot . using RAG(Retrienval Augemented Generation) and agentic AI .

from dotenv import load_dotenv
load_dotenv()
import streamlit as st
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai.embeddings import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import InMemoryVectorStore
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain.tools import tool
import os


st.subheader("MY RAG CHAT BOT 📂")
if "is_uploaded"not in st.session_state:
    st.session_state.is_uploaded=False

if "vector_store"not in st.session_state:
    st.session_state.vector_store=None

if "agent" not in st.session_state:
    st.session_state.agent=None

if "messages"not in st.session_state:
    st.session_state.messages=[]
            

if st.session_state.is_uploaded==False:
    documents=st.file_uploader(label="select your document file",type="pdf",
                              accept_multiple_files=True)
    
    if documents:
        all_docs = []
        for document in documents:
            with open(document.name,"wb") as f:
                f.write(document.getvalue())

            print("Document uploaded successfully..")
            loader=PyPDFLoader(document.name)
            data=loader.load()
            all_docs.extend(data)

        with st.spinner("Processing your document..."):
            splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200)
            splitted_data=splitter.split_documents(all_docs)

            embeddings=GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview",
                                                    api_key=(os.getenv("GOOGLE_API_KEY")))
            
            vector_store=InMemoryVectorStore.from_documents(documents=splitted_data,
                                                            embedding=embeddings)

            st.session_state.vector_store=vector_store

                
            @tool
            def reterival_tool(query:str):
                """ Retrieve details from uploaded documents"""
                print("Question",query)
                docs=vector_store.similarity_search(query,k=3)
                final_context = ""
                for doc in docs:
                    final_context += doc.page_content + "\n"
                return final_context
            
            llm=ChatGroq(model="openai/gpt-oss-20b"
                         ,api_key=(os.getenv("GROQ_API_KEY")) ) 

            agent=create_agent(
                model=llm,
                tools=[reterival_tool],
                system_prompt=("You are a strict retrieval assistant. "
        "You must ONLY answer using the text retrieved from the user's uploaded documents. "
        "If the answer is not found in the documents, reply: 'No relevant information found in the documents.' "
        "Do not generate or assume any information outside the provided context.")
        # "You always call 'reterival_tool' for any user question"
                ) 
            st.session_state.is_uploaded=True
            st.session_state.agent=agent
            st.rerun()
def clear_history():
    st.session_state.messages=[]
with st.sidebar:
  
    st.button("Clear Chat",on_click=clear_history)
    

if st.session_state.is_uploaded==True:
    for message in st.session_state.messages:
        role=message["role"]
        content=message["content"]
        st.chat_message(role).markdown(content)
    query=st.chat_input("Ask your question ")
    if query:
        st.session_state.messages.append({"role":"user","content":query})
        st.chat_message("user").markdown(query)

        ans= st.session_state.agent.invoke({"messages": [{"role": "user", "content": query}]})
        st.session_state.messages.append({"role":"ai","content":ans["messages"][-1].content})
        st.chat_message("ai").markdown(ans["messages"][-1].content)


 
 