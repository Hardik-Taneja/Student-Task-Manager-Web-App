import logging

from flask import Flask, request

from database import init_db
from routes import bp


def configure_logging(app):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    @app.before_request
    def log_api_call():
        if request.path.startswith("/tasks"):
            app.logger.info("API call: %s %s", request.method, request.path)


def create_app():
    app = Flask(__name__)
    configure_logging(app)
    app.register_blueprint(bp)

    with app.app_context():
        init_db()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
