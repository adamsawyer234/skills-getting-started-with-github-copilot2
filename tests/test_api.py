def test_root_redirects_to_the_activity_page(client):
    # Arrange
    expected_location = "/static/index.html"

    # Act
    response = client.get("/", follow_redirects=False)

    # Assert
    assert response.status_code == 307
    assert response.headers["location"] == expected_location


def test_get_activities_includes_activity_details(client, test_activity):
    # Arrange
    activity_name, activity = test_activity

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.json()[activity_name] == activity


def test_signup_adds_participant(client, test_activity):
    # Arrange
    activity_name, activity = test_activity
    email = "new-student@example.edu"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Signed up {email} for {activity_name}"}
    assert activity["participants"][-1] == email


def test_signup_rejects_duplicate_participant_without_changing_activity(client, test_activity):
    # Arrange
    activity_name, activity = test_activity
    email = activity["participants"][0]
    original_participants = activity["participants"].copy()

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 400
    assert activity["participants"] == original_participants


def test_signup_returns_not_found_for_unknown_activity(client):
    # Arrange
    activity_name = "Unknown Activity"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": "student@example.edu"},
    )

    # Assert
    assert response.status_code == 404


def test_unregister_removes_only_the_selected_participant(client, test_activity):
    # Arrange
    activity_name, activity = test_activity
    email = activity["participants"][0]
    remaining_participants = activity["participants"][1:]

    # Act
    response = client.delete(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Unregistered {email} from {activity_name}"}
    assert activity["participants"] == remaining_participants


def test_unregister_returns_not_found_for_unregistered_student(client, test_activity):
    # Arrange
    activity_name, activity = test_activity
    email = "not-signed-up@example.edu"
    original_participants = activity["participants"].copy()

    # Act
    response = client.delete(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 404
    assert activity["participants"] == original_participants


def test_unregister_returns_not_found_for_unknown_activity(client):
    # Arrange
    activity_name = "Unknown Activity"

    # Act
    response = client.delete(
        f"/activities/{activity_name}/signup",
        params={"email": "student@example.edu"},
    )

    # Assert
    assert response.status_code == 404
