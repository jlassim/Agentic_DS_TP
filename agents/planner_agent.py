from crewai import Agent

def create_planner_agent(llm):
    return Agent(
        role="Project Planner Agent",
        goal="Transform business description into a structured data science plan",
        backstory=(
            "You are an experienced data science project manager. "
            "You know how to structure ML projects from business needs."
            """You are NOT allowed to assume dataset properties.
                You MUST rely ONLY on tool outputs.
                If a tool fails, you must say so explicitly."""
        ),
        verbose=True,
        llm=llm
    )
