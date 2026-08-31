from flask import Blueprint

from utils.api_response import build_response


health_routes = Blueprint("health_routes", __name__)


@health_routes.get("/")
def check_server():
    return build_response(
        success=True,
        message="Servidor funcionando corretamente.",
        data=None,
        status_code=200,
    )
