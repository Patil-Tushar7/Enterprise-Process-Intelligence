# Enterprise Process Intelligence

An AI-powered Enterprise Process Intelligence application built for the **MODUS Enterprise AI Build Challenge – Assignment 2**.

The application systematically researches and analyses business processes at scale, generating structured intelligence across AI potential, automation potential, business value, risks, human involvement, and supporting research evidence.

The completed implementation analyses **102 business processes** through the same research and intelligence pipeline and is designed to support the analysis of additional processes using the same mechanism.

## Key Capabilities

For each business process, the application generates structured intelligence including:

* AI potential score
* AI-led / Hybrid / Human-led classification
* Automation potential
* Business purpose
* Key activities
* Current challenges
* AI opportunities
* Relevant technologies
* Business benefits
* Risks
* Human involvement
* Research evidence and supporting sources

## Overview

The goal of the application is to help organizations identify where **AI and automation can create business value across enterprise processes**.

Instead of relying only on general LLM knowledge, the application uses a research and analysis pipeline that:

1. Retrieves relevant external research.
2. Collects supporting evidence and sources.
3. Passes the research to an intelligence analysis layer.
4. Generates structured AI-based process intelligence.
5. Validates and persists the results.
6. Presents the findings through an interactive dashboard.

This approach improves **evidence grounding, consistency, explainability, and reusability**.

## Architecture

```text
                    ┌─────────────────────────┐
                    │      Process Data       │
                    │     CSV / Database      │
                    └────────────┬────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │     Research Agent      │
                    │  Web research + sources │
                    └────────────┬────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │   Intelligence Agent    │
                    │      LLM analysis       │
                    │    Structured output    │
                    └────────────┬────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │       Database          │
                    │    SQLite persistence   │
                    └────────────┬────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │       FastAPI            │
                    │       REST API           │
                    └────────────┬────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │       Streamlit          │
                    │    Interactive UI        │
                    └─────────────────────────┘
```

## Main Components

### 1. Research Agent

The research agent:

* Retrieves relevant information for a business process.
* Collects research evidence and source information.
* Passes relevant research to the intelligence analysis layer.
* Supports retrying failed process analysis.

### 2. Intelligence Agent

The intelligence agent uses generative AI to analyse research and generate structured process intelligence.

The output includes:

* AI potential score
* Process classification
* Automation potential
* AI opportunities
* Relevant technologies
* Business benefits
* Risks
* Human involvement
* Supporting evidence

Structured outputs and validation are used to keep AI-generated information consistent.

### 3. Database

SQLite is used as the persistence layer for the challenge implementation.

The database stores process intelligence and supporting information so that previously processed results can be reused without unnecessarily calling the AI service again.

### 4. FastAPI Backend

FastAPI provides REST endpoints for accessing the process intelligence.

Examples include:

```text
GET /processes
GET /processes/high-automation
GET /processes/human-intensive
GET /processes/{process_id}
```

### 5. Streamlit Dashboard

The Streamlit frontend provides an interactive interface for business users.

Users can:

* View overall process metrics.
* Search processes.
* Filter by business function.
* View AI scores and classifications.
* Explore high-automation processes.
* Review human-intensive processes.
* Select individual processes.
* View detailed AI opportunities, risks, benefits, technologies, and research evidence.

## Challenge Validation

The completed implementation contains:

```text
102 total processes
0 pending processes
0 missing AI scores
0 missing classifications
```

### Classification Distribution

| Classification | Processes |
| -------------- | --------: |
| Hybrid         |        89 |
| AI-led         |         9 |
| Human-led      |         4 |

### AI Potential

```text
Minimum AI potential score: 34
Maximum AI potential score: 77
```

Automation potential uses controlled values:

```text
Low
Medium
High
```

### Process 101 / Extensibility

The application is not dependent on a fixed set of manually generated analysis rows.

A new process can be added to the process library and processed through the same research and intelligence pipeline.

This satisfies the core assignment requirement that an evaluator should be able to introduce an additional process and have the application analyse it using the same mechanism.

## Evaluator Demonstration

The application is designed to support questions such as:

### Analyse all processes

Process records can be systematically processed through the research and intelligence pipeline.

### Show the 10 processes with highest AI potential

Processes can be ranked using their AI potential scores.

### Which processes should remain predominantly human-led?

The application identifies human-intensive processes using process classification and human involvement analysis.

### Show me the research supporting a process

Individual process analysis retains supporting research evidence and source information for inspection.

## Reliability and Explainability

The application separates deterministic software logic from AI-generated analysis.

### Deterministic application logic

Traditional software logic is responsible for:

* Database operations
* API communication
* Data validation
* Processing status
* Scoring and classification rules
* Error handling
* Dashboard rendering

### AI-assisted analysis

Generative AI is used for tasks requiring interpretation and analysis, including:

* Research interpretation
* Identifying AI opportunities
* Identifying relevant technologies
* Identifying risks and business benefits
* Assessing human involvement

Research evidence is retained so users can inspect the sources supporting generated intelligence.

## Failure Handling

The processing pipeline supports retrying failed process analyses.

During development, two processes initially failed:

* Strategic Sourcing
* Email Campaign Management

Both were successfully retried and processed.

Final validation:

```text
Pending processes: 0
```

## Scalability Considerations

For a production enterprise deployment, the architecture could be extended with:

* PostgreSQL or another production database
* Asynchronous processing and task queues
* Horizontal worker scaling
* Caching
* API rate-limit management
* Multiple AI model/provider support
* Multi-tenant data isolation
* Monitoring and centralized logging
* Vector search for larger knowledge collections
* Cloud deployment

The modular architecture allows these components to be introduced without redesigning the complete application.

## Key Design Principles

* **Modularity** — separate AI, data, API, and UI responsibilities.
* **Evidence-based AI** — ground analysis in retrieved research.
* **Structured outputs** — constrain and validate AI responses.
* **Explainability** — retain supporting research evidence.
* **Reliability** — handle failures and retry unsuccessful processing.
* **Scalability** — keep data processing and AI components replaceable.
* **Human oversight** — keep humans involved where decisions require judgment.

## Technology Stack

* Python
* FastAPI
* Streamlit
* SQLite
* Pydantic
* Pandas
* Requests
* Google Generative AI
* Tavily web research
* Git & GitHub

## Project Structure

```text
enterprise-process-intelligence/
│
├── app/
│   ├── agents/
│   │   ├── intelligence_agent.py
│   │   └── research_agent.py
│   │
│   ├── database.py
│   ├── load_data.py
│   ├── main.py
│   └── models.py
│
├── data/
│   ├── process_intelligence.db
│   └── processes.csv
│
├── frontend/
│   └── dashboard.py
│
├── docs/
│
├── tests/
│
├── .gitignore
├── requirements.txt
├── test_gemini.py
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Patil-Tushar7/Enterprise-Process-Intelligence.git
cd Enterprise-Process-Intelligence
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file and add the required AI and research API credentials used by the application.

Do **not** commit API keys or other secrets to GitHub.

## Running the Application

### Start the FastAPI backend

From the project root:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

### Start the Streamlit frontend

Open a second terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/dashboard.py
```

The Streamlit dashboard will normally be available at:

```text
http://localhost:8501
```

Both services need to be running for the complete application to work.

## Challenge Context

This project was developed as part of the **MODUS Enterprise AI Build Challenge – Assignment 2**.

The project demonstrates practical Enterprise AI engineering through:

* AI application architecture
* Agent-based processing
* Web research and evidence retrieval
* Structured LLM outputs
* Backend API development
* Database persistence
* Interactive business dashboards
* Reliability and retry mechanisms
* Explainability
* Human-in-the-loop considerations
* Scalability planning

## Author

**Tushar Patil**

GitHub: https://github.com/Patil-Tushar7
Project: https://github.com/Patil-Tushar7/Enterprise-Process-Intelligence
