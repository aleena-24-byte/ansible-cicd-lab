"""Reject tasks that explicitly discard every error."""
from ansiblelint.rules import AnsibleLintRule


class NoIgnoreErrors(AnsibleLintRule):
    """Do not suppress all task failures."""

    id = "CUSTOM003"
    shortdesc = "Do not use ignore_errors: true"
    description = "Handle expected failures explicitly with failed_when/rescue."
    severity = "HIGH"
    tags = ["custom", "reliability"]
    version_changed = "1.0.0"

    def matchtask(self, task, file=None):
        return task.get("ignore_errors") is True
