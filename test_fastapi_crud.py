from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import pytest

from fastapi_crud import app, Base, get_db

# Setup a test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_db.sqlite"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def run_before_and_after_tests():
    # Setup: clean the database before each test
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    # Teardown

def test_create_user():
    response = client.post("/users/", json={"name": "Alice", "email": "alice@example.com"})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Alice"
    assert data["email"] == "alice@example.com"
    assert "id" in data

def test_create_existing_user():
    client.post("/users/", json={"name": "Alice", "email": "alice@example.com"})
    response = client.post("/users/", json={"name": "Bob", "email": "alice@example.com"})
    assert response.status_code == 400

def test_read_users():
    client.post("/users/", json={"name": "Alice", "email": "alice@example.com"})
    client.post("/users/", json={"name": "Bob", "email": "bob@example.com"})
    response = client.get("/users/")
    assert response.status_code == 200
    assert len(response.json()) == 2

def test_read_single_user():
    post_resp = client.post("/users/", json={"name": "Alice", "email": "alice@example.com"})
    user_id = post_resp.json()["id"]
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Alice"

def test_read_single_user_not_found():
    response = client.get("/users/999")
    assert response.status_code == 404

def test_update_user():
    post_resp = client.post("/users/", json={"name": "Alice", "email": "alice@example.com"})
    user_id = post_resp.json()["id"]
    response = client.put(f"/users/{user_id}", json={"name": "Alice Updated", "email": "alice_new@example.com"})
    assert response.status_code == 200
    assert response.json()["name"] == "Alice Updated"
    assert response.json()["email"] == "alice_new@example.com"

def test_update_user_not_found():
    response = client.put("/users/999", json={"name": "Alice Updated", "email": "alice_new@example.com"})
    assert response.status_code == 404

def test_delete_user():
    post_resp = client.post("/users/", json={"name": "Alice", "email": "alice@example.com"})
    user_id = post_resp.json()["id"]
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 200
    
    get_resp = client.get(f"/users/{user_id}")
    assert get_resp.status_code == 404

def test_delete_user_not_found():
    response = client.delete("/users/999")
    assert response.status_code == 404
