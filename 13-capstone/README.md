# 13 · Capstone

**Phase 6** · Goal: Ship one project that pulls most of the roadmap together.

## Suggested project

An AI assistant service that uses most of the roadmap:

- **FastAPI** backend with Pydantic models and streaming responses (sections 10, 04)
- **RAG** over a document set, with **tool calling** and structured output (section 12)
- **Async** calls to the LLM provider and external APIs (sections 09, 06)
- **Tests** with pytest and mocked LLM calls, structured logging (section 07)
- **Docker** image, environment-based config and CI (section 08)

## Definition of done

- [ ] Runs locally with one command (`docker compose up`)
- [ ] Test suite passes in CI
- [ ] README explains architecture, setup and trade-offs
- [ ] No secrets in the repo; config via environment variables
