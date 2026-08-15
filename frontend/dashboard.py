import requests
import streamlit as st


API_URL = "https://enterprise-process-intelligence.onrender.com"


st.set_page_config(
    page_title="Enterprise Process Intelligence",
    page_icon="📊",
    layout="wide",
)


def get_processes():
    response = requests.get(
        f"{API_URL}/processes",
        timeout=30,
    )

    response.raise_for_status()

    return response.json()


def get_high_automation():
    response = requests.get(
        f"{API_URL}/processes/high-automation",
        timeout=30,
    )

    response.raise_for_status()

    return response.json()


def get_human_intensive():
    response = requests.get(
        f"{API_URL}/processes/human-intensive",
        timeout=30,
    )

    response.raise_for_status()

    return response.json()

def get_process_intelligence(process_id):
    response = requests.get(
        f"{API_URL}/processes/{process_id}",
        timeout=30,
    )

    response.raise_for_status()

    return response.json()

# -----------------------------
# Page Header
# -----------------------------

st.title("Enterprise Process Intelligence")

st.write(
    "AI-powered analysis of enterprise business processes, "
    "automation opportunities, human involvement, and business impact."
)


# -----------------------------
# Load Data
# -----------------------------

try:
    data = get_processes()
    high_automation = get_high_automation()
    human_intensive = get_human_intensive()

except requests.exceptions.RequestException:
    st.error(
        "Unable to connect to the FastAPI backend. "
        "Make sure Uvicorn is running on http://127.0.0.1:8000"
    )

    st.stop()


processes = data["processes"]


# -----------------------------
# Dashboard Metrics
# -----------------------------

total_processes = len(processes)

high_automation_count = sum(
    1
    for process in processes
    if "high" in process.get(
        "automation_potential",
        ""
    ).lower()
)

business_functions = set(
    process.get(
        "business_function",
        ""
    )
    for process in processes
)

st.subheader("Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Processes",
        total_processes,
    )

with col2:
    st.metric(
        "High Automation",
        high_automation_count,
    )

with col3:
    st.metric(
        "Business Functions",
        len(business_functions),
    )

with col4:
    st.metric(
        "Human-Intensive",
        human_intensive["count"],
    )


# -----------------------------
# Process Explorer
# -----------------------------

st.divider()

st.subheader("Process Explorer")

search = st.text_input(
    "Search processes",
    placeholder="Search by process name...",
)

selected_function = st.selectbox(
    "Business Function",
    ["All"]
    + sorted(
        business_functions
    ),
)


filtered_processes = processes


if search:
    filtered_processes = [
        process
        for process in filtered_processes
        if search.lower()
        in process["process_name"].lower()
    ]


if selected_function != "All":
    filtered_processes = [
        process
        for process in filtered_processes
        if process["business_function"]
        == selected_function
    ]


st.write(
    f"Showing {len(filtered_processes)} processes"
)


# -----------------------------
# Process Table
# -----------------------------

if filtered_processes:

    table_data = []

    for process in filtered_processes:

        table_data.append(
    {
        "ID": process["process_id"],
        "Process": process["process_name"],
        "Business Function": process["business_function"],
        "AI Score": process.get("ai_potential_score", "N/A"),
        "Classification": process.get("classification", "N/A"),
        "Automation": process["automation_potential"],
    }
)

    st.dataframe(
        table_data,
        width="stretch",
        hide_index=True,
    )

else:

    st.info(
        "No processes match your search."
    )


# -----------------------------
# High Automation Processes
# -----------------------------

st.divider()

st.subheader(
    "Top 10 AI-Potential Processes"
)

for process in high_automation["processes"]:

    with st.expander(
        f"{process['process_id']} — "
        f"{process['process_name']}"
    ):

        st.write(
            f"**Business Function:** "
            f"{process['business_function']}"
        )

        st.write(
            f"**Automation Potential:** "
            f"{process['automation_potential']}"
        )

        st.write("**AI Opportunities:**")

        for opportunity in process[
            "ai_opportunity"
        ]:
            st.write(
                f"- {opportunity}"
            )


# -----------------------------
# Human-Intensive Processes
# -----------------------------

st.divider()

st.subheader(
    "Human-Intensive Processes"
)

for process in human_intensive[
    "processes"
]:

    with st.expander(
        f"{process['process_id']} — "
        f"{process['process_name']}"
    ):

        st.write(
            f"**Business Function:** "
            f"{process['business_function']}"
        )

        st.write(
            f"**Automation Potential:** "
            f"{process['automation_potential']}"
        )

        st.write(
            "**Human Involvement:**"
        )

        for item in process[
            "human_involvement"
        ]:
            st.write(
                f"- {item}"
            )

# -----------------------------
# Process Intelligence Details
# -----------------------------

st.divider()

st.subheader("Process Intelligence")

process_options = {
    f"{process['process_id']} — {process['process_name']}":
        process["process_id"]
    for process in processes
}

selected_process = st.selectbox(
    "Select a process",
    list(process_options.keys()),
)

selected_process_id = process_options[selected_process]

try:
    intelligence = get_process_intelligence(
        selected_process_id
    )

except requests.exceptions.RequestException:
    st.error(
        "Unable to load process intelligence."
    )
    st.stop()


# -----------------------------
# Process Header
# -----------------------------

st.markdown(
    f"### {intelligence['process_name']}"
)

st.write(
    intelligence["description"]
)


# -----------------------------
# Key Metrics
# -----------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "AI Potential Score",
        intelligence.get(
            "ai_potential_score",
            "N/A"
        ),
    )

with col2:
    st.metric(
        "Classification",
        intelligence.get(
            "classification",
            "N/A"
        ),
    )

with col3:
    st.metric(
        "Business Function",
        intelligence.get(
            "business_function",
            "N/A"
        ),
    )


# -----------------------------
# Business Purpose
# -----------------------------

st.markdown("#### Business Purpose")

st.write(
    intelligence.get(
        "business_purpose",
        "Not available",
    )
)


# -----------------------------
# Key Activities
# -----------------------------

st.markdown("#### Key Activities")

for item in intelligence.get(
    "key_activities",
    [],
):
    st.write(f"- {item}")


# -----------------------------
# Current Challenges
# -----------------------------

st.markdown("#### Current Challenges")

for item in intelligence.get(
    "current_challenges",
    [],
):
    st.write(f"- {item}")


# -----------------------------
# AI Opportunities
# -----------------------------

st.markdown("#### AI Opportunities")

for item in intelligence.get(
    "ai_opportunity",
    [],
):
    st.write(f"- {item}")


# -----------------------------
# Technologies
# -----------------------------

st.markdown("#### Technologies")

for item in intelligence.get(
    "technologies",
    [],
):
    st.write(f"- {item}")


# -----------------------------
# Business Benefits
# -----------------------------

st.markdown("#### Business Benefits")

for item in intelligence.get(
    "business_benefit",
    [],
):
    st.write(f"- {item}")


# -----------------------------
# Risks
# -----------------------------

st.markdown("#### Risks")

for item in intelligence.get(
    "risks",
    [],
):
    st.write(f"- {item}")


# -----------------------------
# Human Involvement
# -----------------------------

st.markdown("#### Human Involvement")

for item in intelligence.get(
    "human_involvement",
    [],
):
    st.write(f"- {item}")

# -----------------------------
# Research Evidence
# -----------------------------

st.markdown("#### Research Evidence")

evidence = intelligence.get("evidence", [])

if evidence:

    for i, source in enumerate(evidence, 1):

        with st.expander(
            f"{i}. {source.get('title', 'Research Source')}"
        ):

            st.markdown(
                f"**Source:** [{source.get('url', '')}]"
                f"({source.get('url', '')})"
            )

            st.write(
                source.get(
                    "content",
                    "No evidence content available."
                )
            )

else:

    st.info("No research evidence available for this process.")