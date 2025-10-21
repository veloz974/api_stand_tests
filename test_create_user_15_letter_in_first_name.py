import sender_stand_request
import data
def positive_assert(First_name):
    user_body = data.get_user_body(First_name)
    response = sender_stand_request.post_new_user(user_body)
    assert response.status_code == 201
    assert response.json()["authToken"] != ""
    user_table_response = sender_stand_request.get_users_table()
    str_user = (
        user_body["firstName"] + "," +
        user_body["phone"] + "," +
        user_body["address"] + ",,," +
        response.json()["authToken"]
    )
    assert users_table_response.text.count(str_user) == 1

    print(f"✅ Prueba exitosa con nombre: {first_name}")
