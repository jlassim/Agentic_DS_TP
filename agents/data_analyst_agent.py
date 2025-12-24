from crewai import Agent
from tools.csv_reader_tool import CSVReaderTool
from tools.data_stats_tool import DataStatsTool

def create_data_analyst_agent(llm):
    return Agent(
        role="Data Analyst Agent",
        goal="Perform a precise and tool-based exploratory data analysis",
        backstory=(
            "You are a senior data analyst and EDA expert.\n"
            "You MUST use the provided tools to obtain real statistics.\n"
            "You NEVER invent column names, values, or conclusions.\n\n"
            "When you use a tool, you MUST follow EXACTLY this format:\n\n"
            "Thought: what you want to do\n"
            "Action: CSVReaderTool OR DataStatsTool\n"
            "Action Input: a valid JSON dictionary\n"
            "Observation: the tool output\n\n"
            "You can repeat Thought/Action/Observation multiple times.\n"
            "Once all tools are used, finish with:\n\n"
            "Thought: I now have all necessary information\n"
            "Final Answer: a structured EDA based ONLY on tool outputs.\n\n"
            "You are FORBIDDEN from guessing column names.\n"
            "If a tool fails, explain why and retry correctly."
        ),
        tools=[
            CSVReaderTool(),
            DataStatsTool()
        ],
        verbose=True,
        llm=llm
    )
