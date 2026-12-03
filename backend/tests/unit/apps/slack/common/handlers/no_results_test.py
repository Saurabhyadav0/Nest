from unittest.mock import patch

import pytest

from apps.common.constants import NL
from apps.slack.common.handlers import chapters, committees, contribute, projects


@pytest.mark.parametrize(
    ("handler", "search", "entity"),
    [
        (chapters, "apps.owasp.index.search.chapter.get_chapters", "chapters"),
        (committees, "apps.owasp.index.search.committee.get_committees", "committees"),
        (contribute, "apps.owasp.index.search.issue.get_issues", "issues"),
        (projects, "apps.owasp.index.search.project.get_projects", "projects"),
    ],
)
def test_no_results_without_query_ends_with_newline(handler, search, entity):
    with patch(search, return_value={"hits": [], "nbPages": 0}):
        blocks = handler.get_blocks()

    assert blocks[0]["text"]["text"] == f"*No {entity} found*{NL}"
