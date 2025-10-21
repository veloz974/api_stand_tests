def test_create_user_has_special_symbol_in_first_name_get_erro_response()
    negative_assert_symbol("\"Ñ%@\",")