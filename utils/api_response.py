from flask import jsonify


def build_response(success, message, data=None, status_code=200):
    body = {
        "success": success,
        "message": message,
        "data": data,
    }
    return jsonify(body), status_code
