from crewai import Task, Crew

from agents.planner_agent import create_planner_agent
from agents.data_analyst_agent import create_data_analyst_agent
from agents.modelling_agent import create_modelling_agent
from agents.report_writer_agent import create_report_writer_agent
from tools.csv_reader_tool import CSVReaderTool
from tools.data_stats_tool import DataStatsTool

from crewai.llm import LLM

# Configuration CORRECTE pour Hugging Face
llm = LLM(
    model="ollama/llama3.1:8b"
)             

# ---------------------------
# INPUTS
# ---------------------------
topic_description = """
We want to analyze a customer dataset to understand patterns
and build predictive models for business decision making.
"""

csv_path = "data/Iris.csv"

# ---------------------------
# AGENTS
# ---------------------------
planner_agent = create_planner_agent(llm)
data_analyst_agent = create_data_analyst_agent(llm)
modelling_agent = create_modelling_agent(llm)
report_writer_agent = create_report_writer_agent(llm)

# ---------------------------
# TASKS
# ---------------------------

task_planning = Task(
    description=(
        "Based on the business description, create a detailed data science plan "
        "including EDA, modelling, evaluation and reporting steps."
    ),
    expected_output="A structured plan with clear steps.",
    agent=planner_agent
)

task_eda = Task(
    description=(
        f"You MUST analyze the dataset at {csv_path} using tools.\n"
        "- Use CSVReaderTool to list REAL column names and dataset shape\n"
        "-Identify the target variable"
        "- Use DataStatsTool to quantify missing values PER column\n"
        "- Explicitly classify columns as numerical or categorical\n"
        "- Provide summary statistics for numerical columns (mean, median, std, min, max)\n"
        "- Provide value counts for categorical columns\n"
        "- Do NOT write generic EDA statements\n"
        "- Base ALL statements on tool outputs"
        "- DO NOT make assumptions without tool output"
    ),
    expected_output=(
        "A detailed EDA report in Markdown  including column types, missing values, summaries, value counts, "
        "and correlations, all derived from the dataset."
    ),
    agent=data_analyst_agent,
    tools=[CSVReaderTool(), DataStatsTool()]  
)

task_modelling = Task(
    description=(
        "Based ONLY on the EDA produced by the Data Analyst, "
        "propose 2–3 baseline models.\n"
        "Do NOT invent dataset properties.\n"
        "Use only information explicitly mentioned in the EDA."
        "- Handle categorical columns appropriately (encoding needed)\n"
        "Include evaluation metrics for each model."

        ),
    expected_output="A clear description of models and metrics.",
    agent=modelling_agent,
    context=[task_eda]
)

task_report = Task(
    description=(
    "Write a technical report based STRICTLY on:\n" 
    "- the project plan\n" 
    "- all the EDA final answer  (detailed from data analyst)\n" 
    "- the modelling proposal\n"
    "Do NOT add new assumptions."
    "Use proper Markdown formatting with tables and bullet points."
    ),
    expected_output="A complete Markdown technical report.",
    agent=report_writer_agent,
    context=[task_planning, task_eda, task_modelling]

)

# ---------------------------
# CREW
# ---------------------------
crew = Crew(
    agents=[
        planner_agent,
        data_analyst_agent,
        modelling_agent,
        report_writer_agent
    ],
    tasks=[
        task_planning,
        task_eda,
        task_modelling,
        task_report
    ],
    verbose=True
)

# ---------------------------
# RUN
# ---------------------------
result = crew.kickoff(
    inputs={
        "topic": topic_description,
        "csv_path": csv_path
    }
)


# ---------------------------
# SAVE REPORT
# ---------------------------
with open("report_final_iris.md", "w", encoding="utf-8") as f:
    f.write(str(result))

print(" Report saved to report_final.md")
