# 🚀 Universal Intelligence RAG

Este é um sistema de **RAG (Retrieval-Augmented Generation)** desenvolvido para ser agnóstico a domínio. Ele permite que usuários subam documentos PDF e conversem com o conteúdo de forma inteligente e contextualizada.

## 🛠️ Tecnologias Utilizadas
- **Linguagem:** Python 3.12
- **Orquestração:** LangChain
- **LLM:** Meta Llama 3.1 (via Groq API)
- **Embeddings:** HuggingFace (all-MiniLM-L6-v2) - *Execução Local*
- **Banco Vetorial:** ChromaDB
- **Interface:** Streamlit

## 💡 Diferenciais Técnicos
- **Eficiência de Hardware:** Otimizado para rodar em máquinas com pouca RAM (4GB), utilizando embeddings leves e processamento de LLM via nuvem.
- **Segurança:** Implementação de sidebar para inserção dinâmica de API Keys, evitando exposição de segredos no código.
- **Arquitetura:** Uso de `RecursiveCharacterTextSplitter` para preservação de contexto semântico durante a fragmentação dos documentos.

## 🚀 Como executar
1. Clone o repositório: `git clone https://github.com/seu-usuario/universal-rag-intelligence.git`
2. Crie um ambiente virtual: `python -m venv venv`
3. Ative o venv: `source venv/bin/activate`
4. Instale as dependências: `pip install -r requirements.txt`
5. Execute o app: `streamlit run main.py`
