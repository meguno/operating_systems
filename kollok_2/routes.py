from flask import Blueprint, jsonify, request, render_template
from models import Task
import datetime

api = Blueprint('api', __name__)

tasks_db = [
    Task(1, "Сходить в зал", "Обязательно в пн, ср и пт", "todo"),
    Task(2, "Сдать коллоквиум", "Написать API на Python", "in_progress")
]
current_id = 2


def log_action(message):
    time = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"[{time}] LOG: {message}")


@api.route('/tasks', methods=['GET'])
def get_tasks():
    log_action("Запрос на получение всех задач")
    tasks_list = [t.to_dict() for t in tasks_db]
    return jsonify(tasks_list), 200


@api.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    log_action(f"Запрос задачи с ID {task_id}")
    task = next((t for t in tasks_db if t.id == task_id), None)
    if task:
        return jsonify(task.to_dict()), 200
    return jsonify({"error": "Task not found"}), 404


@api.route('/tasks', methods=['POST'])
def create_task():
    global current_id
    data = request.get_json()

    if not data or 'title' not in data:
        log_action("Ошибка создания: не передан заголовок")
        return jsonify({"error": "Title is required"}), 400

    current_id += 1
    new_task = Task(
        id=current_id,
        title=data['title'],
        description=data.get('description', ""),
        status=data.get('status', "todo")
    )
    tasks_db.append(new_task)

    log_action(f"Создана новая задача: {new_task.title} (ID: {current_id})")
    return jsonify(new_task.to_dict()), 201


@api.route('/tasks/<int:task_id>', methods=['PUT', 'PATCH'])
def update_task(task_id):
    data = request.get_json()
    task = next((t for t in tasks_db if t.id == task_id), None)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    task.title = data.get('title', task.title)
    task.description = data.get('description', task.description)
    task.status = data.get('status', task.status)

    log_action(f"Обновлена задача ID {task_id}")
    return jsonify(task.to_dict()), 200


@api.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    global tasks_db
    task = next((t for t in tasks_db if t.id == task_id), None)
    if not task:
        return jsonify({"error": "Task not found"}), 404

    tasks_db = [t for t in tasks_db if t.id != task_id]
    log_action(f"Удалена задача ID {task_id}")
    return jsonify({"result": "Task deleted"}), 200


@api.route('/')
def index():
    return render_template('index.html')
