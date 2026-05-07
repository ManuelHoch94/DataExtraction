# Contributing

## Development setup

```bash
# 1. Clone and create a virtual environment
python -m venv .venv
.venv\Scripts\activate       # Windows
# source .venv/bin/activate  # Mac/Linux

# 2. Install all dependencies including dev tools
pip install -r requirements-dev.txt

# 3. Install pre-commit hooks (runs automatically on every commit)
pre-commit install
```

## Branch model

| Branch | Purpose |
|--------|---------|
| `main` | Production-ready code. Protected — no direct pushes. |
| `develop` | Integration branch for features. |
| `feature/<name>` | New features, branched from `develop`. |
| `fix/<name>` | Bug fixes, branched from `develop` (or `main` for hotfixes). |

**GitHub branch protection rules for `main` (configure in repo Settings → Branches):**
- Require PR before merging
- Require status checks to pass: `lint`, `typecheck`, `test`, `sonarcloud`
- Require at least 1 approval
- Do not allow force pushes

## Coding standards

- **Formatting:** `ruff format` (runs automatically via pre-commit)
- **Linting:** `ruff check` — includes security rules (S), bug detection (B), type annotation checks (ANN)
- **Type hints:** All public functions must have full type annotations (`mypy --strict` enforced in CI)
- **Tests:** New code requires corresponding tests; coverage must not drop below 80%

## Running checks locally

```bash
# Format + lint
ruff format .
ruff check .

# Type check
mypy src/

# Tests (fast, no external APIs)
pytest -m "not integration"

# All tests including integration (requires API keys in .env)
pytest
```

## Adding a new LLM provider

1. Add the provider name to `llm_panel.py` combobox options
2. Ensure LiteLLM supports the model string (check `litellm.model_list`)
3. Add an integration test in `tests/test_llm_client.py` marked `@pytest.mark.integration`

## Environment variables

Copy `.env.example` to `.env` and fill in your keys. Never commit `.env`.

```
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
```
