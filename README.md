# PACT-TWIN-research-draft (Sistema RAG e Gêmeos Digitais)

Este projeto é parte de uma tese de pesquisa focada na criação de um **Gêmeo Digital** (Digital Twin) para analisar dados de indivíduos (com foco em saúde mental e métricas de dispositivos vestíveis/wearables). 

O sistema utiliza a arquitetura **RAG (Retrieval-Augmented Generation)** rodando **100% localmente**. A arquitetura foi desenvolvida priorizando a otimização de VRAM, permitindo a execução de LLMs robustos em GPUs com até 6GB de memória, mantendo o processo de embeddings exclusivamente na CPU.

## 🛠️ Stack Tecnológica

* **Gerenciador de Pacotes/Ambiente:** [Pixi](https://pixi.sh/)
* **Orquestração de RAG:** LangChain
* **Modelo de Embeddings:** `paraphrase-multilingual-MiniLM-L12-v2` (HuggingFace)
* **Banco de Dados Vetorial:** ChromaDB (Persistência local)
* **LLM (Large Language Model):** Llama 3.1 8B (via Ollama local)

## ⚙️ Pré-requisitos

1. **Pixi:** Para o gerenciamento do ambiente Python e suas dependências.
   * [Instruções de instalação do Pixi](https://pixi.sh/)
2. **Ollama:** Necessário para rodar o Llama 3.1 localmente.
   * [Instruções de instalação do Ollama](https://ollama.com/)
3. **Baixar o Modelo de Linguagem:**
   Com o Ollama instalado, abra o terminal e rode:
   ```bash
   ollama pull llama3.1:8b
   ```

## 🚀 Como Rodar o Projeto

### 1. Configurando o Ambiente
Na pasta raiz do projeto, instale as dependências. O Pixi garante a reprodutibilidade do ambiente baixando tudo que está no `pixi.toml`.
```bash
pixi install
```

### 2. Fase de Ingestão (Preparação da Base de Treinamento)
Antes de conversar com a IA, é preciso transformar os dados do seu CSV em representações vetoriais.
1. Coloque o seu dataset (ex: `mental_health_wearable_data.csv`) dentro da pasta `data/`.
2. Execute o script de ingestão:
   ```bash
   pixi run python src/ingest.py
   ```
   > **Atenção:** Esta etapa roda os embeddings na **CPU** para não sobrecarregar a placa de vídeo. Pode demorar alguns minutos. Ao terminar, uma pasta `chroma_db/` será gerada no diretório.

### 3. Fase de Inferência (Chat do Gêmeo Digital)
Após o banco vetorial estar criado, inicie a interface interativa no terminal:
```bash
pixi run python src/main.py
```
O sistema abrirá um prompt solicitando que você informe o histórico/estado de um indivíduo. O modelo buscará os indivíduos mais parecidos na base de treinamento e inferirá qual o próximo passo mais adequado a ser seguido.

## 📝 Dica: Registrando Resultados da Pesquisa
Para gravar todas as suas interações no terminal diretamente para um arquivo de texto (útil para comprovação de experimentos e anexos da tese), utilize o seguinte comando no Linux/macOS ou WSL:
```bash
pixi run python main.py 2>&1 | tee log_experimentos.txt
```
__! Projeto gerado usando IA__
