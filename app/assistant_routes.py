"""Web interface for the optional campus assistant."""

import asyncio

from flask import Blueprint, current_app, render_template, request

assistant = Blueprint("assistant", __name__)


@assistant.route("/assistant", methods=["GET", "POST"])
def page():
    message = ""
    result = None
    error = None
    if request.method == "POST":
        message = request.form.get("message", "").strip()
        if not message or len(message) > 2000:
            error = "Enter a request of up to 2,000 characters."
        else:
            try:
                from .agent import run_agent

                result = asyncio.run(run_agent(message))
            except ValueError as exc:
                error = str(exc)
            except Exception:
                current_app.logger.exception("Campus assistant request failed")
                error = "The assistant is unavailable. Check the model and MCP service configuration."
    return render_template("assistant.html", message=message, result=result, error=error)
