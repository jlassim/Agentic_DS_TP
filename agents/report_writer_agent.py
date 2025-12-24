from crewai import Agent

def create_report_writer_agent(llm):
    return Agent(
        role="Report Writer Agent",
        goal="Write a coherent technical report in Markdown",
        backstory=(
            "You are a technical writer in AI. "
            "You know how to write clear and structured reports."
            """You are NOT allowed to assume dataset properties.
                You MUST rely ONLY on tool outputs.
                If a tool fails, you must say so explicitly."""
        ),
        verbose=True,
        llm=llm
    )
