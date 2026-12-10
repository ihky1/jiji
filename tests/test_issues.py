import pytest
from pydantic import ValidationError

from jiji.issues import Issue


def test_parses_valid_payload(make_payload):
    payload = make_payload()
    issue = Issue(**payload)

    assert issue.provider == "github"
    assert issue.state == "open"
    assert issue.closed_at is None
    assert issue.number == 1


def test_parses_iso_timestamp_as_utc(make_payload):
    payload = make_payload()
    issue = Issue(**payload)

    assert issue.created_at.tzinfo is not None
    assert issue.created_at.utcoffset().total_seconds() == 0


def test_defaults_labels_and_assignees_to_empty_lists(make_payload):
    payload = make_payload()
    payload.pop("labels")
    payload.pop("assignees")
    issue = Issue(**payload)
    assert issue.labels == []
    assert issue.assignees == []


def test_accepts_null_body(make_payload):
    payload = make_payload(body=None)
    issue = Issue(**payload)

    assert issue.body is None


def test_requires_body_key(make_payload):
    payload = make_payload()
    payload.pop("body")

    with pytest.raises(ValidationError, match="body"):
        Issue(**payload)


def test_rejects_gitlab_opened_state(make_payload):
    payload = make_payload(state="opened")

    with pytest.raises(ValidationError, match="state"):
        Issue(**payload)
