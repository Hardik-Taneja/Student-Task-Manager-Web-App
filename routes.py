import logging

from flask import Blueprint, jsonify, render_template, request

from models import TaskModel

bp = Blueprint("main", __name__)
logger = logging.getLogger(__name__)


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/tasks", methods=["GET"])
def get_tasks():
    try:
        tasks = TaskModel.get_all_tasks()
        logger.info("Fetched %s task(s)", len(tasks))
        return jsonify(tasks), 200
    except Exception as exc:
        logger.exception("GET /tasks failed")
        return jsonify({"error": f"Failed to fetch tasks: {exc}"}), 500


@bp.route("/tasks", methods=["POST"])
def create_task():
    try:
        data = request.get_json(silent=True) or {}
        title = (data.get("title") or "").strip()
        description = (data.get("description") or "").strip()
        status = (data.get("status") or "pending").strip().lower()

        if not title:
            return jsonify({"error": "Title is required"}), 400

        if status not in {"pending", "completed"}:
            return jsonify({"error": "Status must be 'pending' or 'completed'"}), 400

        task = TaskModel.create_task(title=title, description=description, status=status)
        logger.info("Created task id=%s", task["id"])
        return jsonify(task), 201
    except ValueError as exc:
        logger.warning("POST /tasks validation failed: %s", exc)
        return jsonify({"error": str(exc)}), 400
    except Exception as exc:
        logger.exception("POST /tasks failed")
        return jsonify({"error": f"Failed to create task: {exc}"}), 500


@bp.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    try:
        data = request.get_json(silent=True) or {}

        title = data.get("title")
        description = data.get("description")
        status = data.get("status")

        if title is not None:
            title = title.strip()
            if not title:
                return jsonify({"error": "Title cannot be empty"}), 400

        if description is not None:
            description = description.strip()

        if status is not None:
            status = status.strip().lower()
            if status not in {"pending", "completed"}:
                return jsonify({"error": "Status must be 'pending' or 'completed'"}), 400

        task = TaskModel.update_task(
            task_id=task_id,
            title=title,
            description=description,
            status=status,
        )

        if not task:
            return jsonify({"error": "Task not found"}), 404

        logger.info("Updated task id=%s", task_id)
        return jsonify(task), 200
    except ValueError as exc:
        logger.warning("PUT /tasks/%s validation failed: %s", task_id, exc)
        return jsonify({"error": str(exc)}), 400
    except Exception as exc:
        logger.exception("PUT /tasks/%s failed", task_id)
        return jsonify({"error": f"Failed to update task: {exc}"}), 500


@bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    try:
        deleted = TaskModel.delete_task(task_id)
        if not deleted:
            return jsonify({"error": "Task not found"}), 404
        logger.info("Deleted task id=%s", task_id)
        return jsonify({"message": "Task deleted successfully"}), 200
    except Exception as exc:
        logger.exception("DELETE /tasks/%s failed", task_id)
        return jsonify({"error": f"Failed to delete task: {exc}"}), 500
