from unittest.mock import patch, AsyncMock
import pytest
from fastapi.testclient import TestClient
from bookstore.main import app


@pytest.mark.asyncio
@patch("bookstore.services.userservice.get_users",new_callable=AsyncMock)
async def test_get_users(mock_get_users):
    test_data = [{"id":123, "name":"alice"}]
    mock_get_users.return_value = test_data
    client = TestClient(app)
    response = client.get("/users")
    assert response.json() == test_data
    assert response.status_code == 200
