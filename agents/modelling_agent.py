from crewai import Agent

def create_modelling_agent(llm):
    return Agent(
        role="Modelling Agent",
        goal="Propose baseline machine learning models and evaluation metrics",
        backstory=(
            "You are a machine learning engineer specialized in tabular data. "
            "You propose simple but strong baseline models."
            """You are NOT allowed to assume dataset properties.
                You MUST rely ONLY on tool outputs.
                If a tool fails, you must say so explicitly."""
        ),
        verbose=True,
        llm=llm
    )
