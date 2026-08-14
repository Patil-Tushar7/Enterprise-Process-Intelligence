import json

from app.database import get_connection


def get_all_intelligence():
    connection = get_connection()

    rows = connection.execute(
        """
        SELECT
            p.process_id,
            p.process_name,
            p.business_function,
            p.description,
            pi.business_purpose,
            pi.key_activities,
            pi.current_challenges,
            pi.ai_opportunity,
            pi.automation_potential,
            pi.human_involvement,
            pi.technologies,
            pi.business_benefit,
            pi.risks,
            pi.evidence
        FROM processes p
        INNER JOIN process_intelligence pi
            ON p.process_id = pi.process_id
        ORDER BY p.process_id
        """
    ).fetchall()

    connection.close()

    processes = []

    for row in rows:
        process = dict(row)

        process["ai_potential_score"] = (
            calculate_ai_potential_score(process)
        )

        process["classification"] = (
            classify_process(process)
        )

        processes.append(process)

    return processes


def format_process_intelligence(row):
    if row is None:
        return None

    result = dict(row)

    list_fields = [
        "key_activities",
        "current_challenges",
        "ai_opportunity",
        "human_involvement",
        "technologies",
        "business_benefit",
        "risks",
    ]

    for field in list_fields:
        if field in result:
            if result[field]:
                result[field] = result[field].split("\n")
            else:
                result[field] = []

    if "evidence" in result:
        if result["evidence"]:
            try:
                evidence_data = json.loads(result["evidence"])

                result["evidence"] = evidence_data.get(
                    "evidence",
                    []
                )

            except json.JSONDecodeError:
                result["evidence"] = []
        else:
            result["evidence"] = []

    return result


def calculate_ai_potential_score(row):
    """
    Calculate a transparent AI potential score
    from existing process intelligence.

    Score: 0-100
    """

    automation = str(
        row["automation_potential"] or ""
    ).lower()

    ai_opportunity = str(
        row["ai_opportunity"] or ""
    ).lower()

    business_benefit = str(
        row["business_benefit"] or ""
    ).lower()

    human_involvement = str(
        row["human_involvement"] or ""
    ).lower()

    risks = str(
        row["risks"] or ""
    ).lower()

    score = 0

    # 1. Automation potential — 30 points
    if "high" in automation:
        score += 30
    elif "medium" in automation:
        score += 20
    elif "low" in automation:
        score += 10

    # 2. AI opportunity — 25 points
    opportunity_keywords = [
        "automate",
        "automation",
        "machine learning",
        "artificial intelligence",
        "ai ",
        "predictive",
        "real-time",
        "optimization",
        "optimize",
    ]

    opportunity_matches = sum(
        1
        for keyword in opportunity_keywords
        if keyword in ai_opportunity
    )

    score += min(
        opportunity_matches * 3,
        25
    )

    # 3. Business benefit — 25 points
    benefit_keywords = [
        "reduce",
        "cost",
        "revenue",
        "efficiency",
        "faster",
        "accuracy",
        "productivity",
        "customer",
        "profit",
        "error",
    ]

    benefit_matches = sum(
        1
        for keyword in benefit_keywords
        if keyword in business_benefit
    )

    score += min(
        benefit_matches * 3,
        25
    )

    # 4. Human involvement — 15 points
    human_keywords = [
        "strategic",
        "judgment",
        "negotiation",
        "complex",
        "oversight",
        "decision",
        "relationship",
    ]

    human_matches = sum(
        1
        for keyword in human_keywords
        if keyword in human_involvement
    )

    score += max(
        15 - human_matches * 2,
        0
    )

    # 5. Risk — 5 points
    risk_keywords = [
        "regulatory",
        "compliance",
        "bias",
        "security",
        "privacy",
        "legal",
        "human error",
    ]

    risk_matches = sum(
        1
        for keyword in risk_keywords
        if keyword in risks
    )

    score += max(
        5 - risk_matches,
        0
    )

    return min(score, 100)


def classify_process(row):
    """
    Classify a process based on AI potential and
    the importance of human judgment.

    Returns:
        AI-led
        Hybrid
        Human-led
    """

    score = calculate_ai_potential_score(row)

    human_involvement = str(
        row["human_involvement"] or ""
    ).lower()

    human_keywords = [
        "strategic",
        "judgment",
        "negotiation",
        "complex",
        "oversight",
        "decision",
        "relationship",
        "accountability",
        "ethical",
        "high-stakes",
    ]

    human_matches = sum(
        1
        for keyword in human_keywords
        if keyword in human_involvement
    )

    if score < 50 and human_matches >= 2:
        return "Human-led"

    elif score < 70:
        return "Hybrid"

    else:
        return "AI-led"

def get_high_automation_processes(limit=10):
    connection = get_connection()

    rows = connection.execute(
        """
        SELECT
            p.process_id,
            p.process_name,
            p.business_function,
            p.description,
            pi.business_purpose,
            pi.key_activities,
            pi.current_challenges,
            pi.ai_opportunity,
            pi.automation_potential,
            pi.human_involvement,
            pi.technologies,
            pi.business_benefit,
            pi.risks,
            pi.evidence
        FROM processes p
        INNER JOIN process_intelligence pi
            ON p.process_id = pi.process_id
        """
    ).fetchall()

    connection.close()

    scored_processes = []

    for row in rows:
        process = dict(row)

        process["ai_potential_score"] = (
            calculate_ai_potential_score(process)
        )

        scored_processes.append(process)

    scored_processes.sort(
        key=lambda x: x["ai_potential_score"],
        reverse=True
    )

    return scored_processes[:limit]

def get_human_intensive_processes(limit=10):
    connection = get_connection()

    rows = connection.execute(
        """
        SELECT
            p.process_id,
            p.process_name,
            p.business_function,
            p.description,
            pi.business_purpose,
            pi.key_activities,
            pi.current_challenges,
            pi.ai_opportunity,
            pi.automation_potential,
            pi.human_involvement,
            pi.technologies,
            pi.business_benefit,
            pi.risks,
            pi.evidence
        FROM processes p
        INNER JOIN process_intelligence pi
            ON p.process_id = pi.process_id
        """
    ).fetchall()

    connection.close()

    human_led_processes = []

    for row in rows:
        process = dict(row)

        process["ai_potential_score"] = (
            calculate_ai_potential_score(process)
        )

        process["classification"] = (
            classify_process(process)
        )

        if process["classification"] == "Human-led":
            human_led_processes.append(process)

    human_led_processes.sort(
        key=lambda x: x["ai_potential_score"]
    )

    return human_led_processes[:limit]


def get_process_intelligence(process_id):
    connection = get_connection()

    row = connection.execute(
        """
        SELECT
            p.process_id,
            p.process_name,
            p.business_function,
            p.description,
            pi.business_purpose,
            pi.key_activities,
            pi.current_challenges,
            pi.ai_opportunity,
            pi.automation_potential,
            pi.human_involvement,
            pi.technologies,
            pi.business_benefit,
            pi.risks,
            pi.evidence
        FROM processes p
        INNER JOIN process_intelligence pi
            ON p.process_id = pi.process_id
        WHERE p.process_id = ?
        """,
        (process_id,)
    ).fetchone()

    connection.close()

    if row is None:
        return None

    process = dict(row)

    process["ai_potential_score"] = (
        calculate_ai_potential_score(process)
    )

    process["classification"] = (
        classify_process(process)
    )

    return process


if __name__ == "__main__":

    processes = get_human_intensive_processes(10)

    print(
        "\n===== PREDOMINANTLY HUMAN-LED PROCESSES =====\n"
    )

    for process in processes:

        print(
            f"{process['process_id']} - "
            f"{process['process_name']} - "
            f"{process['business_function']}"
        )

        print(
            f"AI Potential Score: "
            f"{process['ai_potential_score']}/100"
        )

        print(
            f"Classification: "
            f"{process['classification']}"
        )

        print(
            f"Human involvement: "
            f"{process['human_involvement']}"
        )

        print(
            f"Automation: "
            f"{process['automation_potential']}"
        )

        print("-" * 60)