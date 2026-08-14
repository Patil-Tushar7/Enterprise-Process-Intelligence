Enterprise Process Intelligence

An AI-powered Enterprise Process Intelligence application built for the MODUS Enterprise AI Build Challenge – Assignment 2.

The application analyzes business processes and provides structured insights into:

AI potential

Automation potential

AI-led / Hybrid / Human-led classification

Business purpose and key activities

Current challenges

AI opportunities

Relevant technologies

Business benefits

Risks

Human involvement

Research evidence and supporting sources

Overview

The goal of the application is to help organizations identify where AI and automation can create business value across their processes.

Instead of relying only on general LLM knowledge, the application uses a research and analysis pipeline to gather relevant evidence, generate structured intelligence, validate the results, and present the findings through an interactive dashboard.

Architecture

                    ┌─────────────────────────┐
                    │       Process Data      │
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
                    │ Structured AI output     │
                    └────────────┬────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │       Database           │
                    │ SQLite / persistence     │
                    └────────────┬────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │       FastAPI            │
                    │      REST API            │
                    └────────────┬────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │       Streamlit          │
                    │    Interactive UI        │
                    └─────────────────────────┘

Main Components

1. Research Agent

The research agent:

Retrieves relevant information for a business process.

Collects research evidence and source information.

Passes relevant research to the analysis layer.

Supports retrying failed process analysis.

2. Intelligence Agent

The intelligence agent uses AI to analyze the research and generate structured process intelligence.

The output includes fields such as:

AI potential score

Classification

Automation potential

AI opportunities

Technologies

Business benefits

Risks

Human involvement

Structured output and validation are used to keep AI-generated information consistent.

3. Database

SQLite is used as the persistence layer for the challenge implementation.

The database stores process intelligence and supporting information so that previously processed results can be reused without unnecessarily calling the AI service again.

4. FastAPI Backend

FastAPI provides REST endpoints for the application.

Examples include:

GET /processes
GET /processes/high-automation
GET /processes/human-intensive
GET /processes/{process_id}

5. Streamlit Dashboard

The Streamlit frontend provides an interactive interface for business users.

Users can:

View overall process metrics

Search processes

Filter by business function

View process-level AI scores and classifications

Explore high-automation processes

Review human-intensive processes

Select an individual process

View detailed AI opportunities, risks, benefits, technologies, and research evidence

Technology Stack

Python

FastAPI

Streamlit

SQLite

Pydantic

Requests

LLM / Generative AI

Web research

Git & GitHub

Project Structure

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
├── .env
├── .gitignore
├── requirements.txt
└── README.md

Setup

1. Clone the repository

git clone <YOUR_GITHUB_REPOSITORY_URL>
cd enterprise-process-intelligence

2. Create a virtual environment

python -m venv .venv

Activate it on macOS/Linux:

source .venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Configure environment variables

Create a .env file and add the required AI/API credentials used by the application.

Do not commit API keys or other secrets to GitHub.

Running the Application

Start the FastAPI backend

From the project root:

uvicorn app.main:app --reload

The API will be available at:

http://127.0.0.1:8000

Start the Streamlit frontend

Open a second terminal, activate the virtual environment, and run:

streamlit run frontend/dashboard.py

The Streamlit dashboard will normally be available at:

http://localhost:8501

Both services need to be running for the complete application to work.

Data Processing

The application processes a collection of business processes and generates AI-based process intelligence.

The completed challenge dataset contains 102 processes.

Validation performed during development confirmed:

102 total processes

0 pending processes

0 missing AI scores

0 missing classifications

Classification distribution:

89 Hybrid

9 AI-led

4 Human-led

AI potential score range: 34–77

Automation potential is represented using controlled values:

Low
Medium
High

Reliability and Explainability

The application separates deterministic software logic from AI-generated analysis.

Traditional application logic is responsible for:

Database operations

API communication

Data validation

Processing status

Scoring and classification rules

Error handling

Dashboard rendering

AI is used for tasks requiring interpretation and analysis, such as:

Research interpretation

Identifying AI opportunities

Identifying relevant technologies

Identifying risks and business benefits

Assessing human involvement

Research evidence is retained so users can inspect the sources supporting the generated intelligence.

Handling Failures

The processing pipeline supports retrying failed process analyses.

During development, two processes initially failed:

Strategic Sourcing

Email Campaign Management

Both were successfully retried and processed, resulting in:

Pending processes: 0

Scalability Considerations

For a production enterprise deployment, the architecture could be extended with:

PostgreSQL or another production database

Asynchronous processing and task queues

Horizontal worker scaling

Caching

API rate-limit management

Multiple AI model/provider support

Multi-tenant data isolation

Monitoring and centralized logging

Vector search for larger knowledge collections

Cloud deployment

The core modular architecture allows these components to be introduced without redesigning the complete application.

Key Design Principles

Modularity – separate AI, data, API, and UI responsibilities.

Evidence-based AI – ground analysis in retrieved research.

Structured outputs – constrain and validate AI responses.

Explainability – retain supporting research evidence.

Reliability – handle failures and retry unsuccessful processing.

Scalability – keep data processing and AI components replaceable.

Human oversight – keep humans involved where decisions require judgment.

Challenge Context

This project was developed as part of the MODUS Enterprise AI Build Challenge.

The application was designed to demonstrate practical Enterprise AI engineering, including:

AI application architecture

Agent-based processing

Research and evidence retrieval

Structured LLM outputs

Backend API development

Database persistence

Interactive business dashboard

Reliability and validation

Explainability

Scalability considerations

Author

Tushar Patil

GitHub: https://github.com/Patil-Tushar7