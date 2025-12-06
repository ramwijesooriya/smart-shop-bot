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