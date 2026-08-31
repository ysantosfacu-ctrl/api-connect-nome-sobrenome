from flask import Blueprint

from controllers.user_controller import (
    create_user,
    delete_user,
    find_user,
    list_users,
    update_user,
)


user_routes = Blueprint("user_routes", __name__, url_prefix="/users")


@user_routes.get("")
def get_users():
    return list_users()


@user_routes.post("")
def post_user():
    return create_user()


@user_routes.get("/<int:user_id>")
def get_user(user_id):
    return find_user(user_id)


@user_routes.put("/<int:user_id>")
def put_user(user_id):
    return update_user(user_id)


@user_routes.delete("/<int:user_id>")
def remove_user(user_id):
    return delete_user(user_id)
