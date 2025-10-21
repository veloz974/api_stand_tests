import requests
import configuration
import data

def post_new_user(user_body):
    """Envía una solicitud POST para crear un nuevo usuario"""
    response = requests.post(
        configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
        json=user_body,
        headers=data.headers
    )
    return response















