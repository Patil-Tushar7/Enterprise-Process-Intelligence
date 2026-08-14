from app.models import ProcessAnalysis, Evidence


test_process = ProcessAnalysis(
    process_name="Invoice Processing",
    business_purpose="Process supplier invoices and ensure accurate payment.",
    key_activities=[
        "Receive invoice",
        "Extract invoice data",
        "Validate invoice",
        "Approve invoice",
        "Process payment"
    ],
    current_challenges=[
        "Manual data entry",
        "Processing delays",
        "Invoice errors"
    ],
    ai_opportunity=[
        "Automated data extraction",
        "Intelligent invoice matching",
        "Anomaly detection"
    ],
    automation_potential="High",
    human_involvement=[
        "Handle exceptions",
        "Approve unusual invoices"
    ],
    technologies=[
        "OCR",
        "Machine Learning",
        "NLP"
    ],
    business_benefits=[
        "Reduce processing time",
        "Reduce manual effort",
        "Improve accuracy"
    ],
    risks=[
        "Incorrect automated approvals",
        "Data privacy"
    ],
    evidence=[
        Evidence(
            title="Example Source",
            url="https://example.com",
            content="Example research content."
        )
    ]
)

print(test_process)