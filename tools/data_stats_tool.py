import pandas as pd
from crewai.tools import BaseTool

class DataStatsTool(BaseTool):
    """Tool to compute simple statistics"""

    name: str = "DataStatsTool"
    description: str = "Computes simple statistics, missing values, and data types for a CSV."

    def _run(self, csv_path: str):
        df = pd.read_csv(csv_path)

        return {
            "stats": df.describe(include="all").transpose().to_markdown(),
            "missing_values": df.isna().sum().to_markdown(),
            "dtypes": df.dtypes.to_markdown()
        }
