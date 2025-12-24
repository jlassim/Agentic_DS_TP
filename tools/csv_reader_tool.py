import pandas as pd
from crewai.tools import BaseTool

class CSVReaderTool(BaseTool):
    """Tool to read CSV basic information"""

    name: str = "CSVReaderTool"
    description: str = "Reads a CSV file and returns basic info: columns, shape, and a preview."

    def _run(self, csv_path: str, n_rows: int = 5):
        df = pd.read_csv(csv_path)


        return {
            "columns": list(df.columns),
            "shape": df.shape,
            "preview": df.head(n_rows).to_markdown()
        }