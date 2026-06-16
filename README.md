# 🎬 Movie Drashya Director

**Where Imagination Becomes Cinema Through AI.**

Movie Drashya Director is a production-grade AI Film Studio SaaS platform created by **Dev Patel**. It turns a raw movie idea into a complete production package using Django 5, DRF, Channels, Celery, RAG, LangChain-compatible providers, LangGraph-style workflow stages, exports, analytics, notifications, Docker, and a premium glassmorphism UI.

> **Designed & Developed by Dev Patel**

## Core Workflow

```text
User Idea → Director Agent → Screenwriter Agent → Character Agent → Dialogue Agent
→ Storyboard Artist → Poster Designer → Trailer Editor → Marketing Manager
→ Audience Prediction → Box Office Prediction → Moderator → Final Movie Package
```

## Quick Start

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py seed_movie_agents
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Docker

```bash
cp .env.example .env
docker compose up --build
```

## AI Providers

The platform runs with `DEFAULT_AI_PROVIDER=local` without paid keys. Add OpenAI, Anthropic, Gemini, HuggingFace, or Ollama credentials in `.env` to switch providers.

## Architecture

- `accounts/` custom user, profile, auth
- `studio/` projects, movies, scenes, characters, agents, RAG, exports
- `studio/ai/` providers, prompts, tools, graph, workflow, memory
- `studio/rag/` loaders, chunking, embeddings, retriever, vector store
- `analytics/` token usage and system metrics
- `notifications/` user alerts and WebSockets
- `security/` prompt injection defense, audit middleware, validators
- `api/` DRF routers, pagination, throttling, health check

## Credits

Created and maintained by **Dev Patel**.

**Designed & Developed by Dev Patel**
