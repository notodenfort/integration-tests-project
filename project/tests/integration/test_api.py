def test_create_and_get_user_via_api(client):
    user_data = {"name": "Alice", "email": "alice@example.com"}
    post_response = client.post("/users", json=user_data)
    assert post_response.status_code == 201

    get_response = client.get("/users")
    assert get_response.status_code == 200

    users_list = get_response.json
    assert len(users_list) == 1
    assert users_list[0] == user_data