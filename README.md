# Python Developer Roadmap

A hands-on learning track from Python fundamentals to production AI engineering: core skills, libraries, tools, AI and production.

Each section has notes, runnable examples and tests. Commits are added as each topic is learned, so the history shows the progress.

## Plan

| Phase | Sections | Estimate |
|---|---|---|
| 1. Core | [Fundamentals](01-fundamentals/), [Control Flow](02-control-flow/), [Data Structures](03-data-structures/), [Functions & OOP](04-functions-and-oop/) | 1.5 to 2 weeks |
| 2. Working Python | [Data Handling](05-data-handling/), [APIs & Web](06-apis-and-web/), [Testing & Debugging](07-testing-and-debugging/), [Production Python](08-production-python/) | 2 to 3 weeks |
| 3. Concurrency and services | [Async Python](09-async-python/), [Backend for AI](10-backend-for-ai/) | 2 weeks |
| 4. AI/ML libraries | [AI/ML Libraries](11-ai-ml-libraries/) | 2 to 3 weeks |
| 5. LLM engineering | [LLM Engineering](12-llm-engineering/) | 2 to 3 weeks |
| 6. Capstone | [Capstone](13-capstone/) | 1 week |

**Pace:** about 1 to 1.5 hours a day on weekdays, roughly 10 to 12 weeks in total.

## Progress tracker

### Phase 1: Core

**[Fundamentals](01-fundamentals/)**

- [ ] Variables
- [ ] Data Types
- [ ] Operators
- [ ] Type Casting
- [ ] Input / Output
- [ ] Comments

**[Control Flow](02-control-flow/)**

- [ ] if / elif / else
- [ ] for Loops
- [ ] while Loops
- [ ] match / case
- [ ] break / continue
- [ ] Comprehensions

**[Data Structures](03-data-structures/)**

- [ ] Lists
- [ ] Tuples
- [ ] Sets
- [ ] Dictionaries
- [ ] Nested Data
- [ ] Collections

**[Functions & OOP](04-functions-and-oop/)**

- [ ] Functions: Arguments
- [ ] Functions: Lambda
- [ ] Functions: Decorators
- [ ] Functions: Generators
- [ ] Functions: *args / **kwargs
- [ ] OOP: Classes
- [ ] OOP: Objects
- [ ] OOP: Inheritance
- [ ] OOP: Encapsulation
- [ ] OOP: Dataclasses

### Phase 2: Working Python

**[Data Handling](05-data-handling/)**

- [ ] JSON
- [ ] CSV
- [ ] YAML
- [ ] File I/O
- [ ] NumPy
- [ ] Pandas

**[APIs & Web](06-apis-and-web/)**

- [ ] Requests
- [ ] HTTPX
- [ ] REST APIs
- [ ] JSON Responses
- [ ] Authentication
- [ ] Error Handling

**[Testing & Debugging](07-testing-and-debugging/)**

- [ ] pytest
- [ ] Unit Tests
- [ ] Mocking
- [ ] Logging
- [ ] Exceptions
- [ ] Debugging

**[Production Python](08-production-python/)**

- [ ] Git
- [ ] Docker
- [ ] Environment Vars
- [ ] Virtual Envs
- [ ] Dependency Mgmt
- [ ] CI/CD

### Phase 3: Concurrency and services

**[Async Python](09-async-python/)**

- [ ] asyncio
- [ ] async / await
- [ ] Tasks
- [ ] Coroutines
- [ ] Concurrent Calls
- [ ] Async HTTP

**[Backend for AI](10-backend-for-ai/)**

- [ ] FastAPI
- [ ] Pydantic
- [ ] WebSockets
- [ ] API Routes
- [ ] Streaming
- [ ] Background Tasks

### Phase 4: AI/ML libraries

**[AI/ML Libraries](11-ai-ml-libraries/)**

- [ ] NumPy
- [ ] Pandas
- [ ] scikit-learn
- [ ] PyTorch
- [ ] Transformers
- [ ] Hugging Face

### Phase 5: LLM engineering

**[LLM Engineering](12-llm-engineering/)**

- [ ] SDKs: OpenAI
- [ ] SDKs: Anthropic
- [ ] SDKs: Gemini
- [ ] SDKs: Hugging Face
- [ ] Frameworks: LangChain
- [ ] Frameworks: LlamaIndex
- [ ] Frameworks: Pydantic
- [ ] Frameworks: MCP
- [ ] Build: RAG
- [ ] Build: Agents
- [ ] Build: Tool Calling
- [ ] Build: Structured Output

### Phase 6: Capstone

**[Capstone](13-capstone/)**

- [ ] Capstone project shipped

_Total: 83 items._

## Getting started

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e '.[dev]'
ruff check . && pytest
```

CI runs the same lint and test steps on every push and pull request.

## Credits

Topic map based on the *Python Developer Roadmap* infographic by CLCODING. Notes, examples and tests in this repo are my own.

## License

[MIT](LICENSE)
