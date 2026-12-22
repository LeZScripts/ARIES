<div align="center">

<img src="frontend/public/aries-ai.svg" width="100" alt="ARIES Logo">

# ARIES

**Artificial Reasoning and Information Engine for Support**

An AI-powered personal portfolio assistant that enables visitors and recruiters to explore my professional background through natural conversations.

[Live Demo](https://talktoaries.vercel.app/) • [Portfolio](https://portfolio-smoky-ten-72.vercel.app/) • [GitHub](https://github.com/LeZScripts)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-121212?style=for-the-badge)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge&logoColor=white)

</div>

---

## Overview

ARIES is a personal AI assistant designed to make my portfolio interactive and conversational.

Visitors can ask questions about my technical skills, projects, education, experience and professional interests. Recruiters can also provide a job description to evaluate how my skills align with their requirements.

Built using LangChain, LangGraph and FastAPI, ARIES uses custom tools to retrieve information from structured portfolio data, maintain conversational context and generate relevant responses in real time.

## Features

- **Conversational AI** — Natural language interaction with contextual responses.
- **Agentic Tool Calling** — Dynamically selects relevant tools based on user queries.
- **Recruiter Analysis** — Compares job requirements against skills and project evidence.
- **Conversation Memory** — Maintains context across multiple messages within a session.
- **Automatic Summarization** — Summarizes older messages to manage context length.
- **Real-Time Streaming** — Displays responses progressively as they are generated.
- **Dynamic Suggestions** — Generates relevant follow-up questions.
- **Model Fallback** — Automatically switches models when the primary model encounters rate limits.
- **Session Management** — Maintains separate conversations for individual visitors.
- **Responsive Interface** — A dark-themed interface with custom animations.

## Demo

🌐 **[Talk to ARIES](https://talktoaries.vercel.app/)**

### Example Questions

- Who is Lekhit Zambre?
- What are his strongest technical skills?
- Which projects demonstrate his backend development experience?
- Tell me about HireMinds AI.
- Has he worked with FastAPI and MySQL?
- Is he suitable for a Generative AI internship?
- How can I contact him?

### Recruiter Use Case

> We are hiring a Backend Developer Intern with experience in Python, FastAPI, SQL, MySQL, Docker and AWS. Is Lekhit suitable for this role?

ARIES analyzes the requirements and identifies:

- Skills supported by project experience.
- Skills listed in the portfolio.
- Requirements that need further verification.
- Relevant projects demonstrating technical capabilities.

## Tech Stack

| Category | Technologies |
|----------|-------------|
| Programming Languages | Python, JavaScript |
| Frontend | React.js, Vite, CSS |
| Backend | FastAPI, Uvicorn |
| AI Framework | LangChain |
| Agent Memory | LangGraph |
| LLM Provider | Groq |
| Primary Model | GPT-OSS 20B |
| Fallback Model | GPT-OSS 120B |
| Data Validation | Pydantic |
| Data Storage | JSON |
| Response Streaming | NDJSON |
| Package Management | uv, npm |
| Deployment | Vercel, Render |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[React Frontend]
    B --> C[FastAPI Backend]
    C --> D[LangChain Agent]

    D <--> E[Groq LLM]
    D <--> F[LangGraph Memory]
    D <--> G[Custom Tools]

    G --> H[Portfolio JSON Data]

    D --> I[Response Generation]
    I --> J[Dynamic Suggestions]
    I --> K[Recruiter Analysis]

    J --> L[Streaming Response]
    K --> L

    L --> B
```

## How It Works

1. The user submits a question through the React interface.
2. FastAPI validates the incoming request using Pydantic.
3. The backend identifies or creates a conversation session.
4. The LangChain agent processes the question using the conversation history.
5. The agent selects and executes relevant portfolio tools.
6. The tools retrieve information from structured JSON files.
7. The language model generates a response using the retrieved information.
8. The response is streamed to the frontend.
9. Relevant follow-up questions are generated.
10. Conversation history is maintained for subsequent interactions.

## AI Agent Tools

ARIES uses 10 custom tools to retrieve and analyze portfolio information.

| Tool | Purpose |
|------|---------|
| `get_about` | Retrieves personal and professional information |
| `get_skills` | Retrieves categorized technical skills |
| `get_projects` | Retrieves all portfolio projects |
| `get_project_details` | Retrieves details about a specific project |
| `search_projects` | Searches for relevant projects |
| `get_education` | Retrieves academic information |
| `get_experience` | Retrieves professional experience |
| `get_social_links` | Retrieves social and contact links |
| `get_resume` | Retrieves resume information |
| `compare_skills` | Compares job requirements with portfolio evidence |

## Key AI Concepts Implemented

### 1. LLM Integration

ARIES uses Groq to access OpenAI's open-weight GPT-OSS models.

| Configuration | Primary Model | Fallback Model |
|---------------|---------------|----------------|
| Model | GPT-OSS 20B | GPT-OSS 120B |
| Temperature | 0.2 | 0.2 |
| Max Tokens | 1024 | 1024 |
| Timeout | 20 seconds | 30 seconds |
| Max Retries | 0 | 2 |

### 2. Tool Calling

The agent dynamically determines which tools are required to answer a question.

For example, when a visitor asks:

> Which projects has Lekhit built using FastAPI?

The agent can search the project data, retrieve relevant information and generate a contextual response.

### 3. Short-Term Memory

ARIES uses LangGraph's `InMemorySaver` to maintain conversation history.

Each visitor receives a separate session and conversation thread, enabling contextual follow-up questions.

### 4. Summarization Middleware

To manage longer conversations, ARIES automatically summarizes older messages.

- Summarization trigger — 30 messages
- Recent messages retained — 10
- Earlier context preserved through summaries

### 5. Model Fallback

When the primary model encounters a rate limit, custom middleware switches the request to the fallback model.

```mermaid
flowchart TD
    A[User Request] --> B[GPT-OSS 20B]
    B --> C{Rate Limited?}
    C -->|No| D[Generate Response]
    C -->|Yes| E[GPT-OSS 120B]
    E --> D
```

### 6. Recruiter Skill Analysis

The recruiter tool compares explicitly requested technologies against portfolio data using case-insensitive matching.

| Classification | Meaning |
|----------------|---------|
| Project Evidence | Technology used in one or more projects |
| Listed in Skills | Technology mentioned in the skills section |
| Needs Verification | No matching evidence found in the portfolio |

This helps distinguish demonstrated project experience from self-reported skills.

## Project Structure

```text
ARIES/
├── app/
│   ├── data/
│   │   ├── education.json
│   │   ├── experience.json
│   │   ├── profile.json
│   │   ├── projects.json
│   │   ├── skills.json
│   │   └── socials.json
│   │
│   ├── schemas/
│   │   ├── request.py
│   │   └── response.py
│   │
│   ├── tools/
│   │   ├── profile.py
│   │   ├── projects.py
│   │   ├── recruiter.py
│   │   └── skills.py
│   │
│   ├── agent.py
│   ├── analysis.py
│   ├── api.py
│   ├── config.py
│   ├── data_loader.py
│   ├── memory.py
│   ├── middleware.py
│   ├── prompts.py
│   ├── streaming.py
│   └── suggestions.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── Intro.jsx
│   │   ├── Landscape.jsx
│   │   ├── stream.js
│   │   └── main.jsx
│   ├── package.json
│   ├── vercel.json
│   └── vite.config.js
│
├── tests/
│   ├── test_cache.py
│   ├── test_recruiter.py
│   └── test_streaming.py
│
├── main.py
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.13+
- Node.js 22.12+
- npm
- uv
- Groq API Key

### 1. Clone the Repository

```bash
git clone https://github.com/LeZScripts/ARIES.git
cd ARIES
```

### 2. Install Backend Dependencies

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
```

Generate an API key from the [Groq Console](https://console.groq.com/keys).

Keep your API key private and exclude the `.env` file from version control.

### 4. Start the Backend

```bash
uv run uvicorn app.api:app --reload
```

Backend URL — http://127.0.0.1:8000

Swagger UI — http://127.0.0.1:8000/docs

### 5. Start the Frontend

Open a new terminal from the project root.

```bash
cd frontend
npm ci
npm run dev
```

Frontend URL — http://localhost:5173

### 6. Run in Terminal Mode (Optional)

ARIES also supports command-line interaction.

```bash
uv run python main.py
```

Type `exit` to end the conversation.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Backend health check |
| POST | `/chat` | Generate a complete AI response |
| POST | `/chat/stream` | Stream AI response events |
| GET | `/docs` | Interactive API documentation |

### Example Request

```json
{
  "message": "What are Lekhit's backend development skills?"
}
```

### Test Using cURL

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Tell me about Lekhit and his projects."}'
```

### Test Streaming

```bash
curl -N -X POST http://127.0.0.1:8000/chat/stream \
  -H "Content-Type: application/json" \
  -d '{"message":"Which projects use FastAPI?"}'
```

## Deployment

| Service | Platform |
|---------|----------|
| Frontend | Vercel |
| Backend | Render |
| LLM Inference | Groq |

The frontend uses Vercel rewrites to forward chat requests to the FastAPI backend hosted on Render.

## Current Limitations

- Conversation memory is stored in memory and resets when the backend restarts.
- Portfolio information requires manual updates to JSON files.
- Skill matching relies on explicit technology names.
- AI responses depend on model availability and API rate limits.
- Recruiter analysis is intended to assist an initial evaluation and requires human verification.

## Future Improvements

- [ ] Persistent conversation memory
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] Semantic project search
- [ ] Advanced LangGraph workflows
- [ ] PDF-based resume retrieval
- [ ] Voice-based interactions
- [ ] Conversation analytics

## Learning Outcomes

Through this project, I gained practical experience with:

- Large Language Model integration
- Agentic AI development
- Prompt engineering
- Custom tool creation
- LangChain middleware
- LangGraph checkpointing
- Conversation memory management
- Context optimization
- Structured data validation
- Real-time API streaming
- Error handling and model fallback
- Full-stack application deployment

## Author

**Lekhit Zambre**

Backend Developer & AI Enthusiast

- [GitHub](https://github.com/LeZScripts)
- [Portfolio](https://portfolio-smoky-ten-72.vercel.app/)
- [ARIES Live Demo](https://talktoaries.vercel.app/)

---

<div align="center">

**ARIES — Artificial Reasoning and Information Engine for Support**

Built with Python, LangChain, FastAPI and React.

</div>
