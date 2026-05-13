def process_retry(task):

    if task["status"] == "failed":
        task["retry_count"] += 1

    return task