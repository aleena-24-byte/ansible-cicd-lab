"""Reject world-writable file/directory permissions."""
from ansiblelint.rules import AnsibleLintRule


class NoWorldWritable(AnsibleLintRule):
    """Reject world-writable managed files and directories."""

    id = "CUSTOM004"
    shortdesc = "World-writable file mode prohibited"
    description = "Avoid world-write permission bits in file/copy/template tasks."
    severity = "HIGH"
    tags = ["custom", "security"]
    version_changed = "1.0.0"

    def matchtask(self, task, file=None):
        action = task.get("action", {})
        module = action.get("__ansible_module__", "").split(".")[-1]
        if module not in {"file", "copy", "template"}:
            return False
        mode = action.get("mode")
        if mode is None or "{{" in str(mode):
            return False  # dynamic modes need runtime security tests
        try:
            value = int(str(mode), 8)
        except ValueError:
            return False
        return bool(value & 0o002)
