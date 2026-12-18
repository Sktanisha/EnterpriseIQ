EnterpriseIQ – AI-Powered Enterprise Knowledge & Workflow Agent

\<p align="center">   \<strong>Building intelligent enterprise applications with Generative AI, RAG, and Agentic Workflows.\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Status-Under%20Development-orange](https://img.shields.io/badge/Status-Under%20Development-orange)" />   \<img src="[https://img.shields.io/badge/Python-3.9-blue?logo=python](https://img.shields.io/badge/Python-3.9-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)" />   \<img src="[https://img.shields.io/badge/OpenAI-LLM%20Integration-412991?logo=openai](https://img.shields.io/badge/OpenAI-LLM%20Integration-412991?logo=openai)" /> \</p>

## Overview

**EnterpriseIQ** is an AI-powered enterprise knowledge and workflow assistant currently under development.

The goal is to build an intelligent application that enables organizations to interact with internal documents, retrieve relevant information, generate contextual responses, and automate business workflows using Large Language Models (LLMs) and AI agents.

The project explores practical applications of Generative AI, Retrieval-Augmented Generation (RAG), semantic search, and agentic AI architectures.

## Project Objectives

- Build an AI-powered enterprise knowledge assistant.
- Enable document-based question answering with supporting citations.
- Implement Retrieval-Augmented Generation (RAG).
- Develop semantic search capabilities using vector embeddings.
- Create multi-step AI agents and agentic workflows.
- Integrate external APIs and business tools.
- Evaluate AI response quality, relevance, and reliability.

## Technology Stack

The following technologies are being used or planned for implementation.

| Technology | Purpose                             |
| ---------- | ----------------------------------- |
| Python     | Core backend and AI development     |
| FastAPI    | REST API development                |
| OpenAI API | Large Language Model integration    |
| LangChain  | LLM orchestration and RAG           |
| LangGraph  | Multi-step agentic workflows        |
| ChromaDB   | Vector database and semantic search |
| PostgreSQL | Relational data management          |
| React.js   | Frontend development                |
| TypeScript | Frontend programming                |
| Docker     | Containerization                    |
| Pytest     | Application testing                 |

## Planned Features

### 1. Document Ingestion and Processing

- Upload PDF and text documents.
- Extract and process document content.
- Clean and split documents into manageable chunks.
- Prepare documents for embedding generation.

### 2. Retrieval-Augmented Generation (RAG)

- Generate vector embeddings.
- Store document embeddings in ChromaDB.
- Retrieve relevant document chunks using semantic search.
- Generate contextual answers using an LLM.
- Provide source references and supporting citations.

### 3. AI Agent Development

- Build intelligent agents using LangGraph.
- Implement multi-step reasoning workflows.
- Integrate external tools and APIs.
- Introduce human approval for sensitive business actions.

### 4. Enterprise Workflow Automation

- Develop AI-assisted business workflows.
- Integrate application services through REST APIs.
- Support automated IT support and knowledge retrieval use cases.

### 5. AI Evaluation and Reliability

- Evaluate retrieval relevance and answer quality.
- Test responses for factual accuracy and hallucinations.
- Measure system performance and reliability.

## Current Development Progress

| Component                  | Status                  |
| -------------------------- | ----------------------- |
| Project architecture       | Completed               |
| Python virtual environment | Configured Completed    |
| FastAPI application        | Initial setup Completed |
| Backend health endpoint    | Completed               |
| OpenAI Python SDK          | Installed               |
| OpenAI API integration     | Available as backup     |
| NVIDIA NIM integration     | Completed and Tested    |
| Document ingestion         | Completed and Tested    |
| RAG pipeline               | Working                 |
| AI agents                  | Planned                 |
| Frontend dashboard         | Planned                 |
| Evaluation framework       | Planned                 |
| Docker deployment          | Planned                 |

## Project Structure

```text
EnterpriseIQ/
│
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── rag/
│   │   ├── services/
│   │   ├── utils/
│   │   └── main.py
│   │
│   ├── tests/
│   ├── .env.example
│   ├── .gitignore
│   └── requirements.txt
│
├── documents/
├── frontend/
├── docker-compose.yml
└── README.md
```

## Learning and Engineering Focus

This project is also a practical exploration of modern AI engineering concepts, including:

- LLM application development.
- Prompt engineering.
- Retrieval-Augmented Generation (RAG).
- Vector databases and embeddings.
- AI agents and tool calling.
- Backend API architecture.
- Enterprise application integration.
- AI evaluation and responsible AI practices.

## Project Roadmap

- [x] Establish project structure.
- [x] Configure Python development environment.
- [x] Create initial FastAPI application.
- [x] Implement and test health endpoint.
- [x] Install OpenAI Python SDK.
- [x] Complete NVIDIA NIM API integration.
- [x] Test successful AI-generated responses.
 ### Document Ingestion
- [x] PDF and TXT extraction service implemented
- [x] FastAPI document upload endpoint created
- [x] TXT upload successfully tested
- [x] File metadata and character count returned
- [x] Build document ingestion pipeline.
- [x] Text cleaning and chunking
- [x] NVIDIA embedding integration (2,048 dimensions)
- [x] ChromaDB vector strorage
- [x] Semantic similarity search
- [ ] Implement RAG and semantic retrieval.
- [ ] Develop AI agents using LangGraph.
- [ ] Build React frontend.
- [ ] Implement AI evaluation and testing.
- [ ] Containerize and deploy the application.

### RAG Retrieval Quality and Relevance Filtering
Implemented cosine-distance-based relevance filtering using ChromaDB and NVIDIA Nemotron embeddings.

**Features:**
- Semantic document retrieval using query embeddings.
- Cosine-distance-based relevance evaluation.
- Configurable maximum distance threshold (initially 0.60).
- Filtering of irrelevant document chunks before LLM generation.
- Fallback responses when no relevant context is found.
- Source metadata preservation for retrieved chunks.

**Test results:**
- Relevant annual leave question: Successfully retrieved supporting policy information.
- Unrelated office parking question: Rejected irrelevant chunks and returned an appropriate fallback response.

**Next improvement:** More accurate source attribution and duplicate-document handling.

### Source-Grounded Citation System

Implemented evidence-based source attribution in the RAG generation pipeline.

**Features:**
- Assigns unique evidence IDs (S1, S2, S3) to retrieved document chunks.
- Instructs the LLM to cite evidence IDs instead of generating filenames.
- Maintains backend-controlled mappings between evidence IDs, filenames, and chunk indexes.
- Returns source metadata alongside generated answers.

**Validation:** Successfully tested through the FastAPI chat endpoint. The system generated the correct annual paid leave answer and cited the supporting evidence using `[S1]`.

**Next improvement:** Validate generated citation IDs and return only cited sources.

### Citation Validation and Source Attribution

Implemented backend-controlled citation validation in the RAG generation pipeline.

**Key features:**
- Assigns evidence IDs (`S1`, `S2`, `S3`) to retrieved document chunks.
- Maps evidence IDs to source filenames and chunk indexes.
- Extracts citation IDs from LLM-generated responses.
- Validates citations against the retrieved evidence.
- Replaces invalid citations with an invalid-citation marker.
- Returns only sources cited by the generated answer.
- Removes duplicate source references.
- Handles responses without citations.

**Validation results:**

| Test | Result |
|---|---|
| Valid citation | Passed |
| Invalid citation | Passed |
| Multiple valid citations | Passed |
| Missing citation | Passed |
| Duplicate citation | Passed |

**Technologies:** Python, FastAPI, ChromaDB, NVIDIA Nemotron, RAG, Regular Expressions.

**Next:** Improve answer-to-evidence verification and evaluate retrieval quality across multiple documents.

## Project Status

**Work in Progress (WIP)**

EnterpriseIQ is actively being developed. Features listed under planned development are objectives, not yet completed functionality.

More implementation details, technical documentation, and development updates will be added as the project evolves.

---

**Built as a hands-on AI engineering project focused on enterprise Generative AI applications.**

