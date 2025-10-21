headers = {"Content-Type": "application/json"}

def get_user_body(first_name):
    return {
        "firstName": first_name,
        "phone": "+12345678901",
        "address": "Calle Falsa 123"
    }



