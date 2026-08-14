import os

from dotenv import load_dotenv
from google import genai
from tavily import TavilyClient

from app.models import ProcessAnalysis, Evidence
from app.database import get_connection

def get_processes(limit=3):
    connection = get_connection()

    processes = connection.execute(
        """
        SELECT process_id, process_name, business_function, description
        FROM processes
        ORDER BY process_id
        LIMIT ?
        """,
        (limit,)
    ).fetchall()

    connection.close()

    return processes


def get_pending_processes(limit=None):
    connection = get_connection()

    query = """
        SELECT
            p.process_id,
            p.process_name,
            p.business_function,
            p.description
        FROM processes p
        LEFT JOIN process_intelligence pi
            ON p.process_id = pi.process_id
        WHERE pi.process_id IS NULL
        ORDER BY p.process_id
    """

    if limit is not None:
        query += " LIMIT ?"
        processes = connection.execute(
            query,
            (limit,)
        ).fetchall()
    else:
        processes = connection.execute(query).fetchall()

    connection.close()

    return processes


load_dotenv()

# Gemini

# Gemini
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# Tavily
tavily_api_key = os.getenv("TAVILY_API_KEY")
tavily_client = TavilyClient(api_key=tavily_api_key)


def get_process(process_id):
    connection = get_connection()

    process = connection.execute(
        """
        SELECT process_id, process_name, business_function, description
        FROM processes
        WHERE process_id = ?
        """,
        (process_id,)
    ).fetchone()

    connection.close()

    return process


def save_analysis(process_id, analysis):
    connection = get_connection()

    connection.execute(
    """
    DELETE FROM process_intelligence
    WHERE process_id = ?
    """,
    (process_id,)
)

    connection.execute(
        """
        INSERT INTO process_intelligence (
            process_id,
            business_purpose,
            key_activities,
            current_challenges,
            ai_opportunity,
            automation_potential,
            human_involvement,
            technologies,
            business_benefit,
            risks,
            evidence
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            process_id,
            analysis.business_purpose,
            "\n".join(analysis.key_activities),
            "\n".join(analysis.current_challenges),
            "\n".join(analysis.ai_opportunity),
            analysis.automation_potential,
            "\n".join(analysis.human_involvement),
            "\n".join(analysis.technologies),
            "\n".join(analysis.business_benefits),
            "\n".join(analysis.risks),
            analysis.model_dump_json(
                include={"evidence"}
            )
        )
    )

    connection.commit()
    connection.close()

    print(f"Saved analysis for process {process_id}.")

def search_web(query):
    response = tavily_client.search(
        query=query,
        max_results=3
    )

    return response["results"]


def analyze_research(process_name, results):

    research_text = ""

    for result in results:
        research_text += f"""
TITLE: {result['title']}
URL: {result['url']}
CONTENT:
{result['content']}

-------------------------
"""

    prompt = f"""
You are a business process research analyst.

Analyze this business process:

PROCESS:
{process_name}

Use ONLY the research provided below.

RESEARCH:
{research_text}

Analyze the process and provide:

1. Business purpose
2. Key activities
3. Current challenges
4. AI opportunities
5. Automation potential

Return ONLY ONE of these exact values:
- Low
- Medium
- High

Do NOT add explanations, percentages, punctuation, or additional text to this field.
6. Human involvement
7. Relevant technologies
8. Business benefits
9. Risks

IMPORTANT:
- Base your findings on the provided research.
- Do not invent sources.
- Do not create URLs.
- Do not provide evidence in your response.
- The Python application will attach the real Tavily sources separately.
"""

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": ProcessAnalysis,
        },
    )

    analysis = ProcessAnalysis.model_validate_json(response.text)

    # Attach the REAL Tavily sources
    analysis.evidence = [
    Evidence(
        title=result["title"],
        url=result["url"],
        content=result["content"]
    )
    for result in results
]

    return analysis


if __name__ == "__main__":

    # Get 3 processes that do not have an analysis yet
    processes = get_pending_processes()

    successful = []
    failed = []

    for process in processes:

        process_id = process["process_id"]
        process_name = process["process_name"]

        print("\n========================================")
        print(f"Processing: {process_id} - {process_name}")
        print("========================================\n")

        try:

            search_query = (
                f"AI applications, challenges, automation, "
                f"and business impact of {process_name}"
            )

            results = search_web(search_query)

            analysis = analyze_research(
                process_name,
                results
            )

            save_analysis(
                process_id,
                analysis
            )

            successful.append(process_name)

            print(f"Completed: {process_name}")

        except Exception as error:

            failed.append({
                "process_id": process_id,
                "process_name": process_name,
                "error": str(error)
            })

            print(f"FAILED: {process_name}")
            print(f"Error: {error}")

    print("\n========================================")
    print("RUN SUMMARY")
    print("========================================")

    print(f"Pending processes selected: {len(processes)}")
    print(f"Successful: {len(successful)}")
    print(f"Failed: {len(failed)}")

    if failed:

        print("\nFailed processes:")

        for item in failed:
            print(
                f"- {item['process_id']} - "
                f"{item['process_name']}"
            )