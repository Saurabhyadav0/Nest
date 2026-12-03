from unittest.mock import patch

import pytest

from apps.slack.common.handlers import chapters, committees, contribute, projects, users
from apps.slack.common.presentation import EntityPresentation

HIT = {
    "idx_contributors_count": 1,
    "idx_forks_count": 1,
    "idx_leaders": [],
    "idx_location": "",
    "idx_name": "name",
    "idx_project_name": "project",
    "idx_project_url": "https://example.com/project",
    "idx_stars_count": 1,
    "idx_suggested_location": "location",
    "idx_summary": "summary",
    "idx_title": "title",
    "idx_top_contributors": [],
    "idx_updated_at": 0,
    "idx_url": "https://example.com",
}


@pytest.mark.parametrize(
    ("handler", "search", "count"),
    [
        (
            chapters,
            "apps.owasp.index.search.chapter.get_chapters",
            "apps.owasp.models.chapter.Chapter.active_chapters_count",
        ),
        (
            committees,
            "apps.owasp.index.search.committee.get_committees",
            "apps.owasp.models.committee.Committee.active_committees_count",
        ),
        (
            contribute,
            "apps.owasp.index.search.issue.get_issues",
            "apps.github.models.issue.Issue.open_issues_count",
        ),
        (
            projects,
            "apps.owasp.index.search.project.get_projects",
            "apps.owasp.models.project.Project.active_projects_count",
        ),
        (users, "apps.github.index.search.user.get_users", None),
    ],
)
def test_extended_search_link_encodes_query(handler, search, count):
    with patch(search, return_value={"hits": [HIT], "nbPages": 1}):
        if count:
            with patch(count, return_value=1):
                blocks = handler.get_blocks(
                    search_query="c# r&d", presentation=EntityPresentation(include_feedback=True)
                )
        else:
            blocks = handler.get_blocks(
                search_query="c# r&d", presentation=EntityPresentation(include_feedback=True)
            )

    assert "?q=c%23%20r%26d|" in str(blocks)
