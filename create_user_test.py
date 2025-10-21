import sender_stand_request
import data


def positive_assert():
    user_body = data.get_user_body("Aa")

    # Envía la solicitud
    response = sender_stand_request.post_new_user(user_body)

    # Muestra el resultado en consola
    print("Status code:", response.status_code)
    print("Response text:", response.text)

    # Verifica el resultado
    assert response.status_code == 201, f"❌ Error: {response.status_code} - {response.text}"
    print("✅ Usuario creado correctamente con código 201")


positive_assert()
