# FinTech RAG Demo

[![tests](https://github.com/MadameSir3n/fintech-rag-demo/actions/workflows/tests.yml/badge.svg)](https://github.com/MadameSir3n/fintech-rag-demo/actions/workflows/tests.yml)

A RAG pipeline that extracts structured financial data from invoice text using an LLM, scores confidence per field, and stores validated records via a REST API.

---

## Problem

Finance teams process thousands of invoices manually — copying vendor names, amounts, and line items into systems of record. Unstructured documents can't be ingested directly, and manual data entry is slow and error-prone at scale.

## Solution

This pipeline accepts raw invoice text, sends it through an LLM extraction prompt with the OpenAI Python SDK, scores the confidence of each extracted field, validates the result, and persists structured records to a database through a REST API.

## Key Features

- LLM-powered field extraction (vendor, amount, line items, due dates)
- Per-field confidence scoring on every extraction
- Validation API that rejects low-confidence records before persistence
- PostgreSQL-backed storage for audited, normalized records
- React frontend for demo visualization
- Fully Dockerized for single-command deployment

## Tech Stack

- **Python** — backend logic
- **FastAPI** — REST API layer
- **OpenAI Python SDK** — LLM extraction pipeline
- **PostgreSQL** — structured record storage
- **React** — demo frontend
- **Docker / Docker Compose** — deployment

## Example Flow

```
1. POST /validate  →  { "text": "Invoice from Acme Corp, $2,400.00, due 2024-03-15" }
2. The backend sends the text to OpenAI with a structured extraction prompt
3. LLM returns:  { "vendor": "Acme Corp", "amount": 2400.00, "due_date": "2024-03-15" }
4. Confidence scored per field:  vendor=0.97, amount=0.99, due_date=0.91
5. Passes threshold → record written to PostgreSQL
6. Response:  { "invoice_id": "inv_0042", "status": "validated", "confidence": 0.96 }
```

## How to Run

```bash
git clone https://github.com/MadameSir3n/fintech-rag-demo.git
cd fintech-rag-demo
pip install -r requirements.txt
python main.py
# API: http://localhost:8000
# Docs: http://localhost:8000/docs
```

Run tests:

```bash
python -m pytest tests/ -v
```

Or with Docker (includes PostgreSQL + frontend). Copy `.env.example` to `.env` and set your own `POSTGRES_PASSWORD` first; no credentials are stored in the repo, and the database port is bound to localhost only:

```bash
cp .env.example .env
docker-compose up
```

## Known Limitations

- Full LLM extraction requires an OpenAI API key set in `.env`
- Production deployment uses PostgreSQL; local tests use SQLite

## Sample Test Output

```
tests/test_api.py::test_root PASSED
tests/test_api.py::test_validate_invoice PASSED
tests/test_api.py::test_list_invoices_empty PASSED
tests/test_extraction.py::test_extract_invoice_fields PASSED
tests/test_extraction.py::test_validate_extracted_fields_valid PASSED
tests/test_extraction.py::test_validate_extracted_fields_invalid PASSED

6 passed
```

## Why This Matters

Unstructured document processing is one of the most common real-world AI use cases in enterprise. This project demonstrates how to build a reliable extraction pipeline with the validation and confidence scoring that production systems actually need — not just a demo that calls an LLM and prints the result.