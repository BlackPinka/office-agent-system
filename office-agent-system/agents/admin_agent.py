from agents.base_agent import BaseAgent
from core.llm import ask_llm


class AdminAgent(BaseAgent):

    def __init__(self):
        super().__init__("AdminAgent")

    def generate_meeting_minutes(self, transcript):

        prompt = f'''
请整理以下会议记录，生成正式会议纪要：

{transcript}
'''

        return ask_llm(prompt)

    def send_notice(self, content, users):

        result = []

        for user in users:
            result.append(f"已发送通知给 {user}")

        return result

    def execute(self, task):

        if task["type"] == "meeting_minutes":
            return self.generate_meeting_minutes(task["content"])

        if task["type"] == "notice":
            return self.send_notice(
                task["content"],
                task["users"]
            )
