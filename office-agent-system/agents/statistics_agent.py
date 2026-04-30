import pandas as pd
from agents.base_agent import BaseAgent


class StatisticsAgent(BaseAgent):

    def __init__(self):
        super().__init__("StatisticsAgent")

    def generate_report(self, file_path):

        df = pd.read_csv(file_path)

        summary = {
            "rows": len(df),
            "columns": list(df.columns),
            "null_count": df.isnull().sum().to_dict(),
            "describe": df.describe(include='all').to_dict()
        }

        return summary

    def execute(self, task):

        return self.generate_report(task["file"])
