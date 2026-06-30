# PACT-TWIN-research-draft - RAG System Rules

## Context and Hardware Constraints
This project is part of a thesis step. The goal is to develop a 100% locally running RAG (Retrieval-Augmented Generation) system acting as a **Digital Twin**.
**Critical Hardware Constraint:** The machine has **6GB of VRAM**. Controlling VRAM usage is the highest priority to avoid Out of Memory (OOM) errors.

## Tech Stack and Implementation Rules

### 1. Dependency Management
- Exclusively use **Pixi** (`pixi.toml`). The current dependencies primarily come from the `conda-forge` channels.

### 2. Data Ingestion and Processing (`ingest.py`)
- **Current Focus:** CSV files (e.g., wearable mental health data).
- **Rule:** It is mandatory to use the `CSVLoader` from the `langchain-community` package to ensure that the row/column structures of the CSV are not lost during chunking.

### 3. Embeddings Model
- **Model:** `paraphrase-multilingual-MiniLM-L12-v2` (great for multilingual/Portuguese and lightweight).
- **Critical Rule:** The model MUST run on the **CPU** to save VRAM.
  - *Required implementation example:* `HuggingFaceEmbeddings(..., model_kwargs={'device': 'cpu'})`

### 4. Vector Database
- **Technology:** Local `ChromaDB`.
- **Rule:** The database must be instantiated saving to the local disk (use `persist_directory`) so that offline vectorization does not need to be recalculated on every test run.

### 5. LLM and Orchestration (`main.py`)
- **Model:** `llama3.1:8B` (referred to as `llama3.1:8b` in Ollama).
- **Service/Engine:** `Ollama` running locally.
- **Integration:** The LLM must be invoked via `ChatOllama` (from the `langchain_ollama` package).

### 6. RAG Architecture (CRITICAL)
- **Manual RAG Loop:** Do NOT use `langchain.chains` (e.g., `create_retrieval_chain`, `create_stuff_documents_chain`) due to version incompatibilities in the `conda-forge` environment. 
- You must implement RAG **manually**:
  1. Retrieve documents via `vectorstore.similarity_search()`.
  2. Join the `page_content` of the retrieved documents into a plain text context.
  3. Send the context and the user query directly to the LLM.

### 7. Digital Twin Prompt
- By the advisor's instruction, the prompt MUST adopt the "Digital Twin" persona and use specific terminology:
  - User input must be treated as `contexto` (the individual's history/status).
  - Retrieved RAG documents must be treated as `baseTreinamento`.
  - The goal is to infer the *next step* for the individual.
- *Required Prompt Structure:*
  ```
  Considere que voce é um agente especializado em gemeo digital e tem a seguinte base de dados para tomar uma decisao baseTreinamento. Infira qual o proximo passa para o individo cujo historico esta em contexto

  contexto = {contexto}
  baseTreinamento = {baseTreinamento}
  ```

---
*Note for AI Agents: When writing or modifying code in this project, strictly respect the libraries listed in `pixi.toml`, the specified VRAM constraints, and the manual RAG architecture rules above.*
