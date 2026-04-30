from agents.base_agent import BaseAgent
from core.llm import ask_llm


class HRAgent(BaseAgent):

    def __init__(self):
        super().__init__("HRAgent")

    def resume_screening(self, resume_text):

        prompt = f'''
请分析以下简历，判断是否适合岗位。

输出：
1. 技能匹配度
2. 风险点
3. 推荐等级

简历：
{resume_text}
'''

        return ask_llm(prompt)

    def attendance_analysis(self, attendance_data):

        prompt = f'''
请分析以下考勤异常：

{attendance_data}

自动推理异常原因。
'''

        return ask_llm(prompt)

    def salary_assistant(self, employee_data):

        base = employee_data["base_salary"]
        overtime = employee_data["overtime"]
        leave = employee_data["leave_days"]

        salary = base + overtime * 100 - leave * 200

        return {
            "employee": employee_data["name"],
            "salary": salary
        }

    def execute(self, task):

        if task["type"] == "resume":
            return self.resume_screening(task["content"])

        if task["type"] == "attendance":
            return self.attendance_analysis(task["content"])

        if task["type"] == "salary":
            return self.salary_assistant(task["content"])
