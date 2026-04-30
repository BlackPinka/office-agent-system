from agents.trigger_agent import TriggerAgent
from agents.admin_agent import AdminAgent
from agents.hr_agent import HRAgent
from agents.statistics_agent import StatisticsAgent
from agents.workflow_agent import WorkflowAgent
from agents.exception_agent import ExceptionAgent
from agents.feedback_agent import FeedbackAgent

from core.logger import log


class OfficeWorkflow:

    def __init__(self):

        self.trigger_agent = TriggerAgent()

        self.admin_agent = AdminAgent()
        self.hr_agent = HRAgent()
        self.statistics_agent = StatisticsAgent()
        self.workflow_agent = WorkflowAgent()

        self.exception_agent = ExceptionAgent()
        self.feedback_agent = FeedbackAgent()

    def process(self, task):

        category = self.trigger_agent.classify(task["text"])

        log(f"任务分类: {category}")

        result = None

        try:

            if category == "admin":
                result = self.admin_agent.execute(task)

            elif category == "hr":
                result = self.hr_agent.execute(task)

            elif category == "statistics":
                result = self.statistics_agent.execute(task)

            elif category == "workflow":
                result = self.workflow_agent.execute(task)

            status = self.exception_agent.monitor(result)

            self.feedback_agent.send_feedback(
                task.get("user", "admin"),
                str(result)
            )

            return {
                "status": status,
                "result": result
            }

        except Exception as e:
            return {
                "error": str(e)
            }
