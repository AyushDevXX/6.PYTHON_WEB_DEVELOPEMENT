from flask import Blueprint, request
from controllers.task_controller import create_task, get_task, update_task, delete_task

# Create a Blueprint for task-related routes
taskroute = Blueprint('taskcontroller', __name__)

@taskroute.route("/createtask", methods=["POST"])
def handle_create_task():
    return create_task()

@taskroute.route("/gettask", methods=["GET"])
def handle_get_task():
    return get_task()

@taskroute.route("/updatetask", methods=["PUT"])
def handle_update_task():
    return update_task()

@taskroute.route("/deletetask", methods=["DELETE"])
def handle_delete_task():
    return delete_task()
