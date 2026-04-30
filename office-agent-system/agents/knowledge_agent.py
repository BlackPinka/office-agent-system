from agents.base_agent import BaseAgent


class KnowledgeAgent(BaseAgent):

    def __init__(self):
        super().__init__("KnowledgeAgent")

        self.knowledge = {
            "attendance_rule": "迟到超过30分钟记为异常",
            "salary_rule": "加班费按100元/小时计算"
        }

    def query(self, key):
        return self.knowledge.get(key)
