import uuid
from datetime import datetime

# Estructura: { username: [ task_dict, ... ] }
TASKS_STORE = {}

def list_tasks_for_user(username):
    return TASKS_STORE.get(username, [])

def add_task_for_user(username, title, description):
    task = {
        'id': str(uuid.uuid4()),
        'title': title,
        'description': description,
        'created_at': datetime.utcnow().isoformat() + 'Z',
    }
    TASKS_STORE.setdefault(username, []).append(task)
    return task

def get_task_for_user(username, task_id):
    for t in TASKS_STORE.get(username, []):
        if t['id'] == task_id:
            return t
    return None

def delete_task_for_user(username, task_id):
    tasks = TASKS_STORE.get(username, [])
    for i, t in enumerate(tasks):
        if t['id'] == task_id:
            tasks.pop(i)
            return True
    return False