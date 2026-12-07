
"""Flask application for the DevOps CI/CD practical project."""

from flask import Flask, jsonify


def create_app():
    """Create and configure the Flask application."""
    flask_app = Flask(__name__)

    @flask_app.route("/")
    def index():
        @flask_app.route("/")
        def index():
            """Return basic service information."""
            return jsonify({
                "service": "devops-ci-app",
                "version": "1.0.0",
                "status": "running"
            })

    @flask_app.route("/health")
    def health():
        """Return the application health status."""
        return jsonify({"status": "ok"}), 200

    return flask_app


app = create_app()
