import pytest


@pytest.fixture
def make_payload():
    def _make(**overrides):
        payload = {
            "provider": "github",
            "repo": "author/repo",
            "number": 1,
            "title": "title",
            "body": "body",
            "state": "open",
            "labels": ["label_1", "label_2"],
            "author": "author",
            "assignees": ["assignee_1", "assignee_2"],
            "created_at": "2026-12-09T10:00:00Z",
            "updated_at": "2026-12-09T10:00:00Z",
            "closed_at": None,
            "url": "https://github.com/owner/repo/issues/1",
        }
        payload.update(overrides)
        return payload

    return _make
