# 🛍️ Smart Shop AI Assistant (SaaS)

A production-ready RAG (Retrieval-Augmented Generation) Chatbot designed for e-commerce. It intelligently routes user queries between an **Inventory Engine** (for stock/price checks) and a **Policy Engine** (for semantic search on return rules).

## 🚀 Features

-   **Hybrid Intelligence:** Combines structured data analysis (Excel/SQL) with unstructured semantic search (Vector DB).
-   **Multi-Tenancy:** Supports multiple shops via `shop_id`.
-   **Rate Limiting:** Protects API endpoints using Redis (Token Bucket algorithm).
-   **Containerized:** Fully Dockerized for easy deployment on Railway, AWS, or Azure.
-   **Modern Stack:** Python 3.11, FastAPI, LangChain, Google Gemini, Pinecone, Streamlit.

## 🛠️ Tech Stack

-   **Brain:** Google Gemini 2.0 Flash (via LangChain)
-   **Memory:** Redis (for Rate Limiting)
-   **Knowledge Base:** Pinecone (Vector Database)
-   **Backend:** FastAPI
-   **Frontend:** Streamlit
-   **DevOps:** Docker & Docker Compose

## 📂 Project Structure

```text
├── app/
│   ├── api/          # API Endpoints (FastAPI)
│   ├── core/         # Configuration & Security logic
│   └── services/     # AI Logic (Inventory Tool + RAG Brain)
├── data/             # Sample Inventory.xlsx and Policy.pdf
├── scripts/          # Data generation and Ingestion scripts
├── frontend.py       # Streamlit UI
├── Dockerfile        # Container instructions
└── docker-compose.yml# Orchestration
```

## 🏗️ System Architecture

```mermaid
graph TD
    %% Styles
    classDef user fill:#f9f,stroke:#333,stroke-width:2px;
    classDef frontend fill:#e1f5fe,stroke:#0277bd,stroke-width:2px;
    classDef backend fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px;
    classDef ai fill:#fff3e0,stroke:#ef6c00,stroke-width:2px;
    classDef data fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px;

    %% Nodes
    User([👤 User]):::user
    UI[🖥️ Streamlit Frontend]:::frontend
    API[⚙️ FastAPI Backend]:::backend
    
    subgraph "🧠 Intelligence Layer"
        Agent[🤖 LangChain Router Agent]:::ai
        LLM[✨ Google Gemini 2.0 Flash]:::ai
    end

    subgraph "🛠️ Tool Layer"
        PandasTool["📊 Inventory Tool<br/>(Pandas/Excel)"]:::data
        VectorTool["🔍 Policy Tool<br/>(Redis Vector DB)"]:::data
    end

    %% Data Sources
    Excel[(Inventory.xlsx)]:::data
    PDF[(Policy.pdf)]:::data

    %% Connections
    User <-->|Chat| UI
    UI <-->|HTTP /json| API
    API <-->|Invoke| Agent
    Agent <-->|Reasoning| LLM
    
    %% Routing Logic
    Agent -- "Structured Query<br/>(Price/Stock)" --> PandasTool
    Agent -- "Unstructured Query<br/>(Rules/Warranty)" --> VectorTool
    
    PandasTool <-->|Read| Excel
    VectorTool <-->|Semantic Search| PDF
    ```
