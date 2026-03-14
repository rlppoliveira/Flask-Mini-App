# utils/responses.py

from flask import jsonify

def success_response(data, status_code=200):
    """
    Retorna resposta JSON padrão de sucesso.
    """
    return jsonify({
        "success": True,
        "data": data
    }), status_code


def error_response(message, status_code):
    """
    Retorna resposta JSON padrão de erro.
    """
    return jsonify({
        "success": False,
        "error": message
    }), status_code