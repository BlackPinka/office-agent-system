from apscheduler.schedulers.blocking import BlockingScheduler

from core.workflow import OfficeWorkflow

workflow = OfficeWorkflow()

scheduler = BlockingScheduler()


@scheduler.scheduled_job('cron', hour=18)
def attendance_job():

    task = {
        "text": "考勤统计",
        "type": "attendance",
        "content": "员工A迟到，员工B缺卡"
    }

    result = workflow.process(task)

    print(result)


scheduler.start()
