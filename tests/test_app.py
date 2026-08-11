from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_activities_response_is_not_cached():
    response = client.get("/activities")

    assert response.status_code == 200
    assert response.headers["cache-control"] == "no-store, no-cache, must-revalidate, max-age=0"


def test_unregister_participant_from_activity():
    activity_name = "Chess Club"
    activity = client.get("/activities").json()[activity_name]
    participant = activity["participants"][0]

    response = client.delete(f"/activities/{activity_name}/participants/{participant}")

    assert response.status_code == 200
    assert response.json()["message"] == f"Unregistered {participant} from {activity_name}"

    updated_activity = client.get("/activities").json()[activity_name]
    assert participant not in updated_activity["participants"]
