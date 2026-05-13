import json

from services.execution_store import initialize_tasks
from services.scheduler import schedule_tasks

def execute_pipeline(file_path):

    with open(file_path, "r") as f:
        payloads = json.load(f)

    tasks = initialize_tasks(payloads)

    tasks[0]["status"] = "failed"

    scheduled_tasks = schedule_tasks(tasks)

    return scheduled_tasks