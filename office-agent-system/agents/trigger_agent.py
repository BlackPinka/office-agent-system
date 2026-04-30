from agents.base_agent import BaseAgent


class TriggerAgent(BaseAgent):

    def __init__(self):
        super().__init__("TriggerAgent")

    def classify(self, task):

        text = task.lower()

        if "考勤" in text:
            return "hr"

        if "简历" in text:
            return "hr"

        if "会议" in text:
            return "admin"

        if "统计" in text:
            return "statistics"

        if "审批" in text:
            return "workflow"

        return "unknown"
