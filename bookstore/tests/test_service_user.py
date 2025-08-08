import pytest
from unittest.mock import patch, AsyncMock
from bookstore.main import app
from fastapi.testclient import TestClient

@pytest.mark.asyncio
@patch("bookstore.db.database.get_users", new_callable=AsyncMock)
async def test_get_user(mock_get_user):
    mock_get_user.return_value = {}
    client = TestClient(app)
    response = client.get("/users")
    assert response.status_code == 200
