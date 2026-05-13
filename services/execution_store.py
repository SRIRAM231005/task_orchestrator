from models.task_models import DEFAULT_TASK

def initialize_tasks(task_payloads):

    tasks = []

    for payload in task_payloads:

        task = DEFAULT_TASK
        task["task_id"] = payload["task_id"]

        tasks.append(task)

    return tasks