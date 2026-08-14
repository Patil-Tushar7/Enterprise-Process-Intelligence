from app.database import get_connection


connection = get_connection()

row = connection.execute(
    """
    SELECT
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
    FROM process_intelligence
    WHERE process_id = ?
    ORDER BY id DESC
    LIMIT 1
    """,
    (1,)
).fetchone()

connection.close()


if row:
    print("\n===== SAVED ANALYSIS =====\n")

    print("Process ID:", row["process_id"])
    print("\nBusiness Purpose:")
    print(row["business_purpose"])

    print("\nAutomation Potential:")
    print(row["automation_potential"])

    print("\nTechnologies:")
    print(row["technologies"])

    print("\nRisks:")
    print(row["risks"])

    print("\nEvidence:")
    print(row["evidence"])

else:
    print("No analysis found.")