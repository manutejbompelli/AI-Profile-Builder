# AI-Powered Profile Builder - Architecture

## Overview

The application follows an agent-based AI workflow where each agent performs a specific task. Instead of sending a single prompt to the language model, the application retrieves public information, processes it, validates the generated output, and finally presents a structured profile.

## Architecture

```
User
   │
   ▼
Streamlit UI
   │
   ▼
Orchestrator
   │
   ├── Search Agent
   │        │
   │        ▼
   │   DuckDuckGo Search
   │
   ├── Retriever Agent
   │        │
   │        ▼
   │   Webpage Content Extraction
   │
   ├── Profile Agent
   │        │
   │        ▼
   │   Groq Llama 3.3 70B
   │
   └── Validator Agent
            │
            ▼
     Structured JSON Output
            │
            ▼
      Streamlit Interface
```

## AI Workflow

### Step 1 – Search Agent

Searches publicly available sources using the person's name and context.

### Step 2 – Retriever Agent

Downloads relevant webpages and extracts meaningful textual content.

### Step 3 – Profile Agent

Uses the retrieved information as context for the language model and generates a structured profile.

### Step 4 – Validator Agent

Checks whether all required profile sections are present and reports any missing information.

### Step 5 – User Interface

Displays the generated profile in a structured format through Streamlit.

## Design Decisions

- Modular agent-based architecture
- Public-source retrieval before generation
- Structured JSON output
- Missing information handled explicitly
- Separation of retrieval, generation, and validation
