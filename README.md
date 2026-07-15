# AI-Powered Profile Builder

## Overview

AI-Powered Profile Builder is a web application that generates a structured profile of a public individual using publicly available information and an AI model.

The user provides a person's name and a short context (for example, "Satya Nadella" and "CEO of Microsoft"). The application searches reliable public sources, retrieves relevant information, generates a structured profile using an LLM, validates the generated output, and displays the results through a Streamlit interface.

The project demonstrates an end-to-end AI workflow using multiple agents instead of relying on a single prompt.

---

## Features

- Searches publicly available information based on name and context
- Retrieves and processes webpage content
- Generates a structured profile using an LLM
- Displays references used during generation
- Handles missing information gracefully
- Modular agent-based architecture
- Interactive Streamlit interface

---

## Tech Stack

- Python
- Streamlit
- Groq API (Llama 3.3 70B Versatile)
- BeautifulSoup
- Requests
- DuckDuckGo Search
- Pydantic
- python-dotenv

---

## Project Structure

```
AI-Profile-Builder
│
├── agents
│   ├── search_agent.py
│   ├── retriever_agent.py
│   ├── profile_agent.py
│   ├── validator_agent.py
│   └── orchestrator.py
│
├── model
│   └── profile_schema.py
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

## AI Workflow

The application follows a multi-step AI pipeline.

### 1. Search Agent

Searches public sources using the person's name and context.

### 2. Retriever Agent

Downloads and extracts useful textual information from the retrieved webpages.

### 3. Profile Agent

Uses the retrieved content as context and generates a structured profile using a Large Language Model.

### 4. Validator Agent

Validates the generated profile to ensure that all required sections are present.

### 5. Streamlit UI

Displays the generated profile in a clean and user-friendly interface.

---

## Generated Profile

The application generates the following sections whenever publicly available:

- Executive Summary
- Basic Details
- Biography
- Career Timeline
- Education
- Interests
- Estimated Net Worth
- Recent News or Public Activities
- References
- Missing Information

---

## Installation

Clone the repository

```bash
git clone https://github.com/your-username/AI-Profile-Builder.git
```

Move into the project directory

```bash
cd AI-Profile-Builder
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GROQ_API_KEY=YOUR_API_KEY
```

Run the application

```bash
streamlit run app.py
```

---

## Example

### Input

```
Name: Satya Nadella

Context: CEO of Microsoft
```

### Output

The application generates a structured profile containing:

- Executive Summary
- Biography
- Education
- Career Timeline
- Interests
- Estimated Net Worth
- Recent News
- References
- Missing Information

---

## Design Decisions

- Used an agent-based architecture to separate responsibilities.
- Search, retrieval, profile generation, and validation are implemented as independent modules.
- Public source references are included with every generated profile.
- Missing information is reported instead of being fabricated.
- The application is designed to work for any public individual, not just the sample input.

---

## Future Improvements

- Better source ranking and filtering
- Semantic search using embeddings
- Retrieval-Augmented Generation (RAG) with a vector database
- Export profile as PDF
- Improved conflict detection across multiple sources

---

## Author

Manutej Bompelli