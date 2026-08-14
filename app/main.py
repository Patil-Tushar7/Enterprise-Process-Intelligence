from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.database import (
    add_process,
    get_connection,
)

from app.agents.intelligence_agent import (
    get_all_intelligence,
    get_high_automation_processes,
    get_human_intensive_processes,
    get_process_intelligence,
    format_process_intelligence,
    calculate_ai_potential_score,
    classify_process,
)


class ProcessCreate(BaseModel):
    process_name: str
    business_function: str
    description: str


app = FastAPI(
    title="Enterprise Process Intelligence API",
    description="AI-powered enterprise process intelligence system",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Enterprise Process Intelligence API",
        "status": "running",
    }


@app.get("/processes")
def get_processes():

    processes = get_all_intelligence()

    formatted_processes = []

    for process in processes:

        process = dict(process)

        process["ai_potential_score"] = (
            calculate_ai_potential_score(process)
        )

        process["classification"] = (
            classify_process(process)
        )

        formatted_processes.append(
            format_process_intelligence(process)
        )

    return {
        "count": len(formatted_processes),
        "processes": formatted_processes,
    }


@app.get("/processes/high-automation")
def high_automation_processes():
    processes = get_high_automation_processes(10)

    formatted_processes = []

    for process in processes:

        process = dict(process)

        process["classification"] = (
            classify_process(process)
        )

        formatted_processes.append(
            format_process_intelligence(process)
        )

    return {
        "count": len(formatted_processes),
        "processes": formatted_processes,
    }


@app.get("/processes/human-intensive")
def human_intensive_processes():

    processes = get_human_intensive_processes(10)

    formatted_processes = []

    for process in processes:

        result = format_process_intelligence(process)

        result["ai_potential_score"] = (
            process["ai_potential_score"]
        )

        result["classification"] = (
            process["classification"]
        )

        formatted_processes.append(result)

    return {
        "count": len(formatted_processes),
        "processes": formatted_processes,
    }


@app.post("/processes")
def create_process(process: ProcessCreate):
    connection = get_connection()

    row = connection.execute(
        "SELECT MAX(process_id) AS max_id FROM processes"
    ).fetchone()

    next_id = (row["max_id"] or 0) + 1

    connection.close()

    try:
        add_process(
            next_id,
            process.process_name,
            process.business_function,
            process.description,
        )

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    return {
        "message": "Process created successfully",
        "process_id": next_id,
        "process_name": process.process_name,
        "business_function": process.business_function,
        "description": process.description,
    }


@app.get("/processes/{process_id}")
def process_intelligence(process_id: int):
    process = get_process_intelligence(process_id)

    if process is None:
        raise HTTPException(
            status_code=404,
            detail=f"Process {process_id} not found",
        )

    process = dict(process)

    process["ai_potential_score"] = (
        calculate_ai_potential_score(process)
    )

    process["classification"] = (
        classify_process(process)
    )

    return format_process_intelligence(process)