from flask import request

from data.user_store import generate_next_id, users
from utils.api_response import build_response


def validate_user_data(data):
    if not isinstance(data, dict):
        return False

    name = data.get("name")
    email = data.get("email")

    return (
        isinstance(name, str)
        and bool(name.strip())
        and isinstance(email, str)
        and bool(email.strip())
    )


def get_user_by_id(user_id):
    for user in users:
        if user["id"] == user_id:
            return user
    return None


def list_users():
    return build_response(
        success=True,
        message="Usuários listados com sucesso.",
        data=users.copy(),
        status_code=200,
    )


def create_user():
    data = request.get_json(silent=True)

    if not validate_user_data(data):
        return build_response(
            success=False,
            message="Nome e e-mail são obrigatórios.",
            data=None,
            status_code=400,
        )

    new_user = {
        "id": generate_next_id(),
        "name": data["name"].strip(),
        "email": data["email"].strip(),
    }
    users.append(new_user)

    return build_response(
        success=True,
        message="Usuário cadastrado com sucesso.",
        data=new_user,
        status_code=201,
    )


def find_user(user_id):
    user = get_user_by_id(user_id)

    if user is None:
        return build_response(
            success=False,
            message="Usuário não encontrado.",
            data=None,
            status_code=404,
        )

    return build_response(
        success=True,
        message="Usuário encontrado com sucesso.",
        data=user,
        status_code=200,
    )


def update_user(user_id):
    user = get_user_by_id(user_id)

    if user is None:
        return build_response(
            success=False,
            message="Usuário não encontrado.",
            data=None,
            status_code=404,
        )

    data = request.get_json(silent=True)

    if not validate_user_data(data):
        return build_response(
            success=False,
            message="Nome e e-mail são obrigatórios.",
            data=None,
            status_code=400,
        )

    user["name"] = data["name"].strip()
    user["email"] = data["email"].strip()

    return build_response(
        success=True,
        message="Usuário atualizado com sucesso.",
        data=user,
        status_code=200,
    )


def delete_user(user_id):
    user = get_user_by_id(user_id)

    if user is None:
        return build_response(
            success=False,
            message="Usuário não encontrado.",
            data=None,
            status_code=404,
        )

    users.remove(user)

    return build_response(
        success=True,
        message="Usuário removido com sucesso.",
        data={"id": user_id},
        status_code=200,
    )
