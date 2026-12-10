"""Small To-Do API used for the Deploy-and-Observe assignment."""
import logging
import os
import time

from flask import Flask, jsonify, request, g

from .logging_config import setup_logging

# TODO: put your own name / student ID here (shows up in every log line)
STUDENT = os.getenv("STUDENT_INFO", "Youssef - 20232022140")

setup_logging()
log = logging.getLogger("todo-app")


def create_app():
    app = Flask(__name__)
    todos = {}          # in-memory store: id -> todo dict
    counter = {"next": 1}

    @app.before_request
    def start_timer():
        g.start = time.perf_counter()

    @app.after_request
    def log_request(response):
        duration_ms = round((time.perf_counter() - g.start) * 1000, 2)
        level = logging.ERROR if response.status_code >= 500 else (
            logging.WARNING if response.status_code >= 400 else logging.INFO)
        log.log(level, "request handled", extra={"fields": {
            "student": STUDENT,
            "method": request.method,
            "path": request.path,
            "status": response.status_code,
            "duration_ms": duration_ms,
        }})
        return response

    @app.get("/health")
    def health():
        return jsonify(status="ok", todos=len(todos))

    @app.get("/todos")
    def list_todos():
        return jsonify(list(todos.values()))

    @app.post("/todos")
    def create_todo():
        data = request.get_json(silent=True) or {}
        title = (data.get("title") or "").strip()
        if not title:
            log.warning("validation failed: empty title",
                        extra={"fields": {"student": STUDENT}})
            return jsonify(error="title is required"), 400
        todo = {"id": counter["next"], "title": title, "done": False}
        todos[todo["id"]] = todo
        counter["next"] += 1
        log.info("todo created", extra={"fields": {"student": STUDENT, "todo_id": todo["id"]}})
        return jsonify(todo), 201

    @app.delete("/todos/<int:todo_id>")
    def delete_todo(todo_id):
        if todo_id not in todos:
            return jsonify(error="not found"), 404
        del todos[todo_id]
        log.info("todo deleted", extra={"fields": {"student": STUDENT, "todo_id": todo_id}})
        return "", 204

    @app.get("/slow")
    def slow():
        """Deliberately slow endpoint - used later to show a slow trace / latency panel."""
        time.sleep(1.5)
        return jsonify(status="slow but ok")

    @app.get("/error")
    def error():
        """Deliberately fails - used later to show error logs / alerts."""
        log.error("simulated failure", extra={"fields": {"student": STUDENT}})
        return jsonify(error="simulated failure"), 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
