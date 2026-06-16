# Multi-Agent Code Analysis and Refactoring System

A full-stack code analysis application that combines automated quality, security, and patch generation using multiple specialized agents.

## What it does

This project analyzes Python code using a multi-agent architecture:

- **Quality analysis**: runs `radon` and `pylint` on the code, then uses an LLM to produce structured issue reports.
- **Security analysis**: runs `bandit` and uses an LLM to identify security issues.
- **Supervisor**: merges, normalizes, deduplicates, and ranks findings from all agents.
- **Patch generation**: uses an LLM to generate a minimal fix patch for important issues, validates the patch, and creates a diff against the original code.
- **Frontend UI**: provides a Next.js web interface to submit code, view reports, and inspect suggested fixes.

## Project structure

- `frontend/` - Next.js user interface
- `src/` - backend code and orchestration logic
  - `src/api.py` - FastAPI server entrypoint
  - `src/core/` - orchestrator and LLM wrapper
  - `src/agents/` - quality, security, and supervisor agents
  - `src/codegen/` - patch generation, diff creation, validation
  - `src/tools/` - linter tool wrappers for radon, pylint, bandit
- `tests/` - unit tests for agent and orchestration behavior
- `data/` - prompts and sample repo scaffolding

## Requirements

- Python 3.11+ (or compatible Python 3.x)
- Node.js 20+ / npm
- `GROQ_API_KEY` environment variable for the Groq API
- Python packages:
  - `fastapi`
  - `uvicorn`
  - `requests`
  - `python-dotenv`
  - `radon`
  - `pylint`
  - `bandit`
- Frontend packages installed via `npm`

## Setup

1. Clone the repository:

```bash
git clone <repo-url> code-analyzer
cd code-analyzer
```

2. Create and activate a Python virtual environment:

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install Python dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install fastapi uvicorn requests python-dotenv radon pylint bandit
```

4. Create a `.env` file in the root directory with your Groq API key:

```text
GROQ_API_KEY=your_api_key_here
```

5. Install frontend dependencies:

```bash
cd frontend
npm install
cd ..
```

## Running the application

### Start the backend API

From the project root:

```bash
uvicorn src.api:app --reload --host 0.0.0.0 --port 8000
```

### Start the frontend

In a second terminal, from `frontend/`:

```bash
cd frontend
npm run dev
```

### Open the UI

Visit:

```text
http://localhost:3000
```

The frontend should connect to the backend at `http://localhost:8000` and allow you to submit Python code for analysis.

## Usage

- Paste or type Python code into the frontend UI.
- Submit the code to run quality and security analysis.
- Review the agent findings, severity levels, and suggested patch output.

## Testing

Run the Python test suite from the root:

```bash
pytest
```

## Notes

- The backend currently depends on `GROQ_API_KEY` to call the Groq LLM endpoint.
- The quality agent combines static analysis tools with LLM interpretation.
- The security agent runs Bandit and enriches the output via an LLM.
- Patch generation is limited to the first 2,000 characters of code and the first 5 findings.

## Extending the system

To add more agents or analysis capabilities:

- create a new agent in `src/agents`
- update `src/core/orchestrator.py` to include the new agent
- adjust `src/agents/supervisor.py` if normalization or merging rules change
- add frontend support in `frontend/app` as needed
