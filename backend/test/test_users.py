import pytest


@pytest.mark.asyncio
async def test_create_user_success(client, auth_headers, test_data):
    response = await client.post(
        "/api/v1/users",
        headers=auth_headers,
        json={
            "email": "newstudent@test.com",
            "password": "password123",
            "full_name": "New Student",
            "role_id": "student",
        },
    )

    assert response.status_code == 201
    assert response.json()["email"] == "newstudent@test.com"
    assert response.json()["role_id"] == "student"


@pytest.mark.asyncio
async def test_create_user_duplicate_email(
    client,
    auth_headers,
    test_data,
):
    response = await client.post(
        "/api/v1/users",
        headers=auth_headers,
        json={
            "email": "student@test.com",
            "password": "password123",
            "full_name": "Another Student",
            "role_id": "student",
        },
    )

    assert response.status_code == 409


@pytest.mark.asyncio
async def test_create_user_invalid_role(client, auth_headers):
    response = await client.post(
        "/api/v1/users",
        headers=auth_headers,
        json={
            "email": "invalid@test.com",
            "password": "password123",
            "full_name": "Invalid User",
            "role_id": "unknown",
        },
    )

    assert response.status_code == 422


@pytest.mark.asyncio
async def test_create_user_group_for_non_student(
    client,
    auth_headers,
    test_data,
):
    response = await client.post(
        "/api/v1/users",
        headers=auth_headers,
        json={
            "email": "teacher2@test.com",
            "password": "password123",
            "full_name": "Another Teacher",
            "role_id": "teacher",
            "group_id": test_data["group_id"],
        },
    )

    assert response.status_code == 422


@pytest.mark.asyncio
async def test_get_users_success(client, auth_headers, test_data):
    response = await client.get(
        "/api/v1/users",
        headers=auth_headers,
    )

    assert response.status_code == 200
    assert len(response.json()) == 3


@pytest.mark.asyncio
async def test_student_cannot_get_users(client, test_data):
    response = await client.get(
        "/api/v1/users",
        headers={
            "Authorization": f"Bearer {test_data['student_token']}"
        },
    )

    assert response.status_code == 403


@pytest.mark.asyncio
async def test_get_users_without_token(client):
    response = await client.get("/api/v1/users")

    assert response.status_code == 401


@pytest.mark.asyncio
async def test_get_nonexistent_user(client, auth_headers):
    response = await client.get(
        "/api/v1/users/00000000-0000-0000-0000-000000000000",
        headers=auth_headers,
    )

    assert response.status_code == 404
