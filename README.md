<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&height=220&text=Autonomous%20Document%20Agent&fontAlign=50&fontAlignY=40&color=timeGradient&customColorList=6,8,12,14,20&fontColor=ffffff&fontSize=36&animation=fadeIn" width="100%" />
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&pause=1000&color=9333EA&center=true&vCenter=true&multiline=true&repeat=true&width=700&height=120&lines=Autonomous+Document+Processing+Agent;Classify+%7C+Extract+%7C+Validate+%7C+Route;Pydantic+AI+%7C+FastAPI+%7C+React+%7C+SSE;PDF+%7C+DOCX+%7C+Invoice+%7C+Contract+%7C+Receipt" alt="Typing SVG" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" />
  <img src="https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white" />
  <img src="https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white" />
  <img src="https://img.shields.io/badge/License-MIT-9333EA?style=for-the-badge" />
</p>

---

## Overview

An agentic document processing system that autonomously classifies uploaded documents, extracts structured data using LLM-powered agents, validates the extracted fields against Pydantic schemas, and routes the output to the appropriate destination — all in real time with a live agent pipeline visible in the UI.

- Upload PDF, DOCX, or TXT documents via drag-and-drop
- **Classifier Agent** — identifies document type (invoice, contract, receipt, report, email)
- **Extractor Agent** — pulls structured fields using GPT-4o-mini with type-specific prompts
- **Validator Agent** — validates output against strict Pydantic schemas with error reporting
- **Router Agent** — routes validated data to mock accounting, contract management, or expense systems
- Real-time SSE streaming — watch each agent work step by step in the UI
- Processing history with full JSON output viewer

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     React Frontend                          │
│  DropZone → AgentPipeline (SSE) → ExtractedData Viewer     │
└──────────────────────┬──────────────────────────────────────┘
                       │ POST /process (multipart)
                       │ ← SSE stream
┌──────────────────────▼──────────────────────────────────────┐
│                   FastAPI Backend                           │
│                                                             │
│  Document Loader → Classifier → Extractor → Validator → Router │
│       ↑                ↑            ↑           ↑            │
│   pdfplumber        GPT-4o       GPT-4o      Pydantic     Logic │
│   python-docx       mini         mini        Schemas              │
└─────────────────────────────────────────────────────────────┘
```

| Agent | Role | Technology |
|:------|:-----|:-----------|
| **Document Loader** | Extract raw text from PDF/DOCX/TXT | pdfplumber, python-docx |
| **Classifier Agent** | Identify document type with confidence score | GPT-4o-mini + JSON mode |
| **Extractor Agent** | Extract type-specific structured fields | GPT-4o-mini + schema prompts |
| **Validator Agent** | Validate fields against Pydantic schemas | Pydantic v2 |
| **Router Agent** | Route output to appropriate destination | Business logic |

---

## Supported Document Types

| Type | Extracted Fields | Destination |
|:-----|:-----------------|:------------|
| **Invoice** | vendor, client, line items, totals, due date | Accounting System |
| **Contract** | parties, dates, value, obligations, governing law | Contract Management |
| **Receipt** | merchant, items, total, payment method | Expense Tracker |
| **Report / Email** | key facts, dates, names, summary | Document Archive |

---

## API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/process` | Upload a document — returns SSE stream of agent steps |
| `GET` | `/health` | Health check |

### SSE Event Types

| Event | Payload |
|-------|---------|
| `step` | `{ agent, status, message, result? }` — agent progress update |
| `complete` | `{ document_type, validated_data, destination, route_output }` |
| `error` | `{ message }` |

---

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- OpenAI API key

### 1. Backend

```bash
cd backend
pip install -r requirements.txt
cp ../.env.example ../.env
# Add your OPENAI_API_KEY to .env
uvicorn main:app --reload --port 8000
```

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
# Open http://localhost:5173
```

### 3. Process a Document

1. Open `http://localhost:5173`
2. Drag and drop a PDF invoice, contract, or receipt
3. Watch the agent pipeline process it step by step in real time
4. View the extracted, validated JSON output and routing destination

---

## Project Structure

```
autonomous-document-agent/
├── backend/
│   ├── main.py                  # FastAPI app with SSE streaming
│   ├── document_loader.py       # PDF, DOCX, TXT text extraction
│   ├── models.py                # Shared Pydantic models
│   ├── agents/
│   │   ├── classifier.py        # Document classification agent
│   │   ├── extractor.py         # Structured field extraction agent
│   │   ├── validator.py         # Pydantic validation agent
│   │   └── router.py            # Output routing agent
│   ├── schemas/
│   │   ├── invoice.py           # Invoice Pydantic schema
│   │   ├── contract.py          # Contract Pydantic schema
│   │   └── receipt.py           # Receipt Pydantic schema
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.jsx              # Main app with SSE consumer
│   │   ├── components/
│   │   │   ├── DropZone.jsx     # Drag-and-drop file upload
│   │   │   ├── AgentPipeline.jsx # Real-time agent step display
│   │   │   └── ExtractedData.jsx # JSON output viewer
│   │   └── index.css
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
└── .env.example
```

---

## Configuration

| Variable | Description | Required |
|:---------|:------------|:---------|
| `OPENAI_API_KEY` | OpenAI API key for GPT-4o-mini | ✅ Yes |

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&height=120&section=footer&color=timeGradient&customColorList=6,8,12,14,20&animation=fadeIn" width="100%" />
</p>
