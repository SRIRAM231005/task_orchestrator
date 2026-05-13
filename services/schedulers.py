from services.retry_handler import process_retry

def schedule_tasks(tasks):

    scheduled = []

    for task in tasks:

        updated_task = process_retry(task)

        scheduled.append(updated_task)

    return scheduled