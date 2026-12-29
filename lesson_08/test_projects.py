import uuid
from project_page import ProjectPage


def make_unique_title(prefix: str = "TestProject") -> str:
    return f"{prefix}_{uuid.uuid4().hex[:8]}"


class TestCreateProject:
    """Тесты для POST /api-v2/projects."""

    def test_create_project_positive(self, base_url, headers):
        page = ProjectPage(base_url, headers)
        title = make_unique_title()
        response = page.create_project(title)

        assert response.status_code == 201
        data = response.json()
        assert "id" in data

    def test_create_project_negative_empty_title(self, base_url, headers):
        page = ProjectPage(base_url, headers)
        response = page.create_project("")

        assert response.status_code == 400


class TestUpdateProject:
    """Тесты для PUT /api-v2/projects/{id}."""

    def test_update_project_positive(self, base_url, headers):
        page = ProjectPage(base_url, headers)
        created = page.create_project(make_unique_title("Before"))
        project_id = created.json()["id"]

        new_title = make_unique_title("After")
        response = page.update_project(project_id, new_title)

        assert response.status_code == 200

        check = page.get_project(project_id)
        assert check.json()["title"] == new_title

    def test_update_project_negative_nonexistent_id(self, base_url, headers):
        page = ProjectPage(base_url, headers)
        response = page.update_project("nonexistent-id-12345", "NewTitle")

        assert response.status_code == 404


class TestGetProject:
    """Тесты для GET /api-v2/projects/{id}."""

    def test_get_project_positive(self, base_url, headers):
        page = ProjectPage(base_url, headers)
        title = make_unique_title()
        created = page.create_project(title)
        project_id = created.json()["id"]

        response = page.get_project(project_id)

        assert response.status_code == 200
        assert response.json()["title"] == title

    def test_get_project_negative_nonexistent_id(self, base_url, headers):
        page = ProjectPage(base_url, headers)
        response = page.get_project("nonexistent-id-12345")

        assert response.status_code == 404
