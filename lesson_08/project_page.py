import requests


class ProjectPage:
    def __init__(self, base_url: str, headers: dict):
        self.base_url = base_url
        self.headers = headers

    def create_project(self, title: str):
        payload = {"title": title}
        return requests.post(
            f"{self.base_url}/projects",
            json=payload,
            headers=self.headers,
        )

    def update_project(self, project_id: str, title: str):
        payload = {"title": title}
        return requests.put(
            f"{self.base_url}/projects/{project_id}",
            json=payload,
            headers=self.headers,
        )

    def get_project(self, project_id: str):
        return requests.get(
            f"{self.base_url}/projects/{project_id}",
            headers=self.headers,
        )
