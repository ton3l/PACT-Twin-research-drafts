from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
import os
import sys

def chat_rag():
    persist_directory = "./chroma_db"
    
    if not os.path.exists(persist_directory):
        print(f"[ERRO] Banco vetorial '{persist_directory}' não encontrado.")
        print("Você precisa rodar o script de ingestão ('ingest.py') primeiro!")
        sys.exit(1)

    print("Inicializando o modelo de Embeddings (na CPU)...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
        model_kwargs={'device': 'cpu'}
    )

    print("Carregando o Banco de Dados ChromaDB...")
    vectorstore = Chroma(persist_directory=persist_directory, embedding_function=embeddings)

    print("Conectando ao Llama 3.1:8b (Ollama local)...")
    llm = ChatOllama(
        model="llama3.1:8b",
        temperature=0.1,
    )

    print("\n" + "="*50)
    print("SISTEMA RAG MANUAL PRONTO! (Digite 'sair' para encerrar)")
    print("="*50)

    while True:
        try:
            user_input = input("\nSua pergunta: ")
            if user_input.lower() in ['sair', 'exit', 'quit']:
                break
                
            if not user_input.strip():
                continue
                
            print("Pensando... (Buscando contexto e gerando resposta)")
            
            # --- FLUXO RAG MANUAL ---
            # 1: Busca manual no banco de dados (Retrieval)
            # Retorna as 3 partes do CSV mais semelhantes à pergunta
            docs = vectorstore.similarity_search(user_input, k=3)
            
            # 2: Constrói o contexto como texto puro
            context_text = "\n\n".join([doc.page_content for doc in docs])
            
            # 3: Monta o Prompt explícito (Generation)
            baseTreinamento = context_text
            contexto = user_input
            
            prompt = f"""Considere que voce é um agente especializado em gêmeo digital e tem a seguinte base de dados para tomar uma decisao baseTreinamento. Infira qual o proximo passo para o individo cujo historico esta em contexto

contexto = {contexto}
baseTreinamento = {baseTreinamento}"""
            
            # 4: Envia para o LLM
            messages = [HumanMessage(content=prompt)]
            response = llm.invoke(messages)
            
            print("\n🤖 Resposta do Llama:")
            print(response.content)
            
            # Exibir as fontes (útil para auditoria na tese)
            print("\n---")
            print("Metadados das fontes utilizadas:")
            for i, doc in enumerate(docs):
                lines = doc.page_content.split('\n')
                # Tenta pegar apenas as primeiras linhas para não poluir o terminal
                print(f" -> Registro {i+1} | {lines[0]} | {lines[4] if len(lines) > 4 else ''}")
                print(lines)
                    
        except KeyboardInterrupt:
            print("\nEncerrando...")
            break
        except Exception as e:
            print(f"\n[ERRO] Falha durante a execução: {e}")

if __name__ == "__main__":
    chat_rag()
