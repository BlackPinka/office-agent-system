from agents.base_agent import BaseAgent


class ExceptionAgent(BaseAgent):

    def __init__(self):
        super().__init__("ExceptionAgent")

    def monitor(self, result):

        if result is None:
            return {
                "status": "error",
                "message": "任务失败"
            }

        return {
            "status": "success"
        }
