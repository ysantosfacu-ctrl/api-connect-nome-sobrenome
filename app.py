from flask import Flask

from routes.health_routes import health_routes
from routes.user_routes import user_routes


def create_app():
    app = Flask(__name__)
    # O Flask recebe JSON de forma integrada por meio de request.get_json().
    app.json.sort_keys = False
    app.register_blueprint(health_routes)
    app.register_blueprint(user_routes)
    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
