import pytest
from ninja.testing import TestAsyncClient

from djangonaut.urls import api
from first.factories import UserFactory
from first.models import User

pytestmark = pytest.mark.django_db(transaction=True)


@pytest.fixture
def client():
    return TestAsyncClient(api)


@pytest.fixture
def user(db):
    return UserFactory()


@pytest.fixture
def users(db):
    return UserFactory.create_batch(3)


class TestUserCreate:
    async def test_create_success(self, client):
        data = {
            "username": "john",
            "email": "john@test.com",
            "password": "pw123",
            "first_name": "John",
            "last_name": "Doe",
        }
        resp = await client.post("/users/", json=data)
        assert resp.status_code == 200
        result = resp.json()
        assert result["username"] == data["username"]
        assert result["first_name"] == data["first_name"]
        assert "password" not in result

    async def test_create_duplicate_username(self, client, user):
        resp = await client.post("/users/", json={
            "username": user.username,
            "email": "other@test.com",
            "password": "pw123",
        })
        assert resp.status_code == 409

    async def test_create_invalid_first_name(self, client):
        resp = await client.post("/users/", json={
            "username": "john",
            "email": "john@test.com",
            "password": "pw123",
            "first_name": "จอห์น",
        })
        assert resp.status_code == 422


class TestUserList:
    async def test_list_empty(self, client):
        resp = await client.get("/users/")
        assert resp.status_code == 200
        assert resp.json() == []

    async def test_list_with_users(self, client, users):
        resp = await client.get("/users/")
        assert resp.status_code == 200
        assert len(resp.json()) == 3


class TestUserGet:
    async def test_get_existing(self, client, user):
        resp = await client.get(f"/users/{user.id}/")
        assert resp.status_code == 200
        assert resp.json()["username"] == user.username

    async def test_get_not_found(self, client):
        resp = await client.get("/users/999/")
        assert resp.status_code == 404


class TestUserUpdate:
    async def test_update_partial(self, client, user):
        resp = await client.put(f"/users/{user.id}/", json={
            "username": "newname",
        })
        assert resp.status_code == 200
        result = resp.json()
        assert result["username"] == "newname"
        assert result["email"] == user.email

    async def test_update_not_found(self, client):
        resp = await client.put("/users/999/", json={"username": "x"})
        assert resp.status_code == 404


class TestUserDelete:
    async def test_delete_existing(self, client, user):
        resp = await client.delete(f"/users/{user.id}/")
        assert resp.status_code == 200
        assert resp.json() == {"success": True}
        assert not await User.objects.filter(id=user.id).aexists()

    async def test_delete_not_found(self, client):
        resp = await client.delete("/users/999/")
        assert resp.status_code == 404
