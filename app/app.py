from flask import Flask, jsonify


def create_app():
    app = Flask(__name__)

    @app.route("/")
    def index():
        return jsonify({
            "service": "devops-ci-app",
            "version": "1.0.0",
            "status": "ok"
        })

    @app.route("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    return app



app = create_app()
