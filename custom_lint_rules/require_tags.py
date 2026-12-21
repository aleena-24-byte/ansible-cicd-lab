"""Require traceable tags on individual Ansible tasks."""
from ansiblelint.rules import AnsibleLintRule


class RequireTags(AnsibleLintRule):
    """Every task must have at least one tag."""

    id = "CUSTOM002"
    shortdesc = "Task requires tags"
    description = "Task tags provide selective execution and auditability."
    severity = "MEDIUM"
    tags = ["custom", "standards"]
    version_changed = "1.0.0"

    def matchtask(self, task, file=None):
        return not bool(task.get("tags"))
