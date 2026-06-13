# Sieve developer commands.

.PHONY: help setup dev backend frontend qdrant test ingest clean

help:
	@echo "Sieve dev commands:"
	@echo ""
	@echo "  make setup      Install dependencies for all components"
	@echo "  make dev        Bring up Qdrant + backend + frontend (3 terminals)"
	@echo "  make backend    Start backend only (port 8000)"
	@echo "  make frontend   Start frontend only (port 5173)"
	@echo "  make qdrant     Start Qdrant only (port 6333)"
	@echo "  make test       Run all tests"
	@echo "  make ingest     Run candidate ingestion pipeline"
	@echo "  make clean      Remove generated files and caches"
	@echo ""

setup:
	@echo ">>> Backend setup..."
	cd backend && pip install -e ".[dev]"
	@echo ">>> Ingestion setup..."
	cd ingestion && pip install -e ".[dev]"
	@echo ">>> Frontend setup..."
	cd frontend && npm install
	@echo ""
	@echo "Setup complete. Next:"
	@echo "  1. cp .env.example .env"
	@echo "  2. Fill in GROQ_API_KEY and GITHUB_TOKEN"
	@echo "  3. make dev"

dev:
	docker-compose up -d qdrant
	@echo ""
	@echo "Qdrant is up at http://localhost:6333"
	@echo ""
	@echo "In a second terminal:  make backend"
	@echo "In a third terminal:   make frontend"

backend:
	cd backend && uvicorn sieve_backend.api.main:app --reload --port 8000

frontend:
	cd frontend && npm run dev

qdrant:
	docker-compose up qdrant

test:
	cd backend && pytest -q
	cd ingestion && pytest -q
	cd frontend && npm test

ingest:
	cd ingestion && python -m sieve_ingestion.cli github --limit 100

clean:
	docker-compose down -v
	find . -name __pycache__ -type d -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete 2>/dev/null || true
	find . -name .pytest_cache -type d -exec rm -rf {} + 2>/dev/null || true
	rm -rf backend/data ingestion/data
