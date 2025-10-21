# Prueba 3: nombre con solo 1 letra (inválido)
def test_create_user_1_letter_in_first_name_get_error_response():
    # Llamamos a la función de prueba negativa pasando un nombre de 1 letra
    negative_assert_symbol("Aa")