# PACT-TWIN-research-draft - RAG System Rules

## Context and Hardware Constraints
This project is part of a thesis step. The goal is to develop a 100% locally running RAG (Retrieval-Augmented Generation) system.
**Critical Hardware Constraint:** The machine has **6GB of VRAM**. Controlling VRAM usage is the highest priority to avoid Out of Memory (OOM) errors.

## Tech Stack and Implementation Rules

### 1. Dependency Management
- Exclusively use **Pixi** (`pixi.toml`). The current dependencies primarily come from the `conda-forge` channels.

### 2. Data Ingestion and Processing
- **Current Focus:** CSV files.
- **Rule:** It is mandatory to use the `CSVLoader` from the `langchain-community` package to ensure that the row/column structures of the CSV are not lost during chunking.

### 3. Embeddings Model
- **Model:** `paraphrase-multilingual-MiniLM-L12-v2` (great for multilingual/Portuguese and lightweight).
- **Critical Rule:** The model MUST run on the **CPU** to save VRAM.
  - *Required implementation example:* `HuggingFaceEmbeddings(..., model_kwargs={'device': 'cpu'})`

### 4. Vector Database
- **Technology:** Local `ChromaDB`.
- **Rule:** The database must be instantiated saving to the local disk (use `persist_directory`) so that offline vectorization does not need to be recalculated on every test run.

### 5. LLM (Large Language Model) and Orchestration
- **Model:** `llama3.1:8B`.
- **Service/Engine:** `Ollama` running locally.
- **Orchestration:** **LangChain**.
- **Integration:** The LLM must be invoked via `ChatOllama` (from the `langchain_ollama` package). Only the LLM and its KV Cache should use the available 6GB of VRAM.

---
*Note for AI Agents: When writing or modifying code in this project, strictly respect the libraries listed in `pixi.toml` and the specified VRAM constraints.*
