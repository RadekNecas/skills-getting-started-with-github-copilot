def test_get_activities_returns_activity_list(client):
    # Arrange
    expected_status = 200

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == expected_status
    assert isinstance(response.json(), dict)
    assert "Chess Club" in response.json()


def test_signup_for_activity_adds_new_participant(client):
    # Arrange
    activity_name = "Chess Club"
    email = "newstudent@mergington.edu"
    expected_status = 200
    expected_message = f"Signed up {email} for {activity_name}"

    # Act
    response = client.post(f"/activities/{activity_name}/signup", params={"email": email})

    # Assert
    assert response.status_code == expected_status
    assert response.json() == {"message": expected_message}


def test_signup_for_activity_returns_400_when_already_registered(client):
    # Arrange
    activity_name = "Chess Club"
    email = "duplicate@mergington.edu"
    client.post(f"/activities/{activity_name}/signup", params={"email": email})

    # Act
    response = client.post(f"/activities/{activity_name}/signup", params={"email": email})

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"


def test_signup_for_missing_activity_returns_404(client):
    # Arrange
    activity_name = "Nonexistent Club"
    email = "student@mergington.edu"

    # Act
    response = client.post(f"/activities/{activity_name}/signup", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_from_activity_removes_participant(client):
    # Arrange
    activity_name = "Basketball Team"
    email = "player@mergington.edu"
    client.post(f"/activities/{activity_name}/signup", params={"email": email})
    expected_status = 200
    expected_message = f"Unregistered {email} from {activity_name}"

    # Act
    response = client.delete(f"/activities/{activity_name}/unregister", params={"email": email})

    # Assert
    assert response.status_code == expected_status
    assert response.json() == {"message": expected_message}


def test_unregister_from_activity_returns_400_when_not_signed_up(client):
    # Arrange
    activity_name = "Programming Class"
    email = "absent@mergington.edu"

    # Act
    response = client.delete(f"/activities/{activity_name}/unregister", params={"email": email})

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student is not signed up for this activity"
