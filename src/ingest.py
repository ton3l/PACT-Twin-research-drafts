import os
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

def run_ingestion(file_path, persist_directory="./chroma_db"):
    print(f"=== INICIANDO INGESTÃO DE DADOS ===")
    print(f"1. Carregando arquivo: {file_path}")
    
    if not os.path.exists(file_path):
        print(f"[ERRO] Arquivo {file_path} não encontrado!")
        return

    loader = CSVLoader(file_path=file_path, encoding='utf-8')
    documents = loader.load()
    print(f"-> Sucesso! {len(documents)} documentos (linhas) carregados.\n")
    
    print("2. Inicializando modelo de Embeddings (na CPU)...")
    # Regra do AGENTS.md: O modelo DEVE rodar na CPU para poupar a VRAM
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
        model_kwargs={'device': 'cpu'}
    )
    
    print(f"3. Gerando vetores e salvando no ChromaDB em: {persist_directory} ...")
    print("-> Isso pode demorar um pouquinho, pois está rodando estritamente na CPU. Aguarde...")
    
    # from_documents já faz o split (se houver) e salva no ChromaDB local
    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=persist_directory
    )
    
    print("\n[SUCESSO] Ingestão e vetorização concluídas! O banco de dados está pronto para o RAG.")

if __name__ == "__main__":
    csv_file = "data/mental_health_wearable_data.csv"
    run_ingestion(csv_file)
