from agents.base_agent import BaseAgent


class WorkflowAgent(BaseAgent):

    def __init__(self):
        super().__init__("WorkflowAgent")

    def approve(self, request):

        workflow_log = {
            "request": request,
            "status": "approved",
            "next_department": "finance"
        }

        return workflow_log

    def execute(self, task):
        return self.approve(task)
