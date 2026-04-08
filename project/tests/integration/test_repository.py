import pytest
from app.repository import add_user, get_user_by_name, get_all_users

def test_add_and_get_user_by_name(db_connection):
    add_user(db_connection, "Alice")
    user = get_user_by_name(db_connection, "Alice")
    assert user is not None
    assert user[1] == "Alice"

def test_add_two_users_and_get_all(db_connection):
    add_user(db_connection, "Bob")
    add_user(db_connection, "Charlie")
    users = get_all_users(db_connection)
    assert len(users) == 2

@pytest.mark.parametrize("name", ["Diana", "Eve", "Frank"])
def test_add_user_parametrized(db_connection, name):
    add_user(db_connection, name)
    user = get_user_by_name(db_connection, name)
    assert user is not None
    assert user[1] == name