from ansiblelint.rules import AnsibleLintRule

class NoShellRule(AnsibleLintRule):
    id = "CUSTOM001"
    shortdesc = "Shell module is not allowed"
    description = "Use Ansible modules instead of shell commands."
    severity = "HIGH"
    tags = ["custom", "security"]
    version_changed = "1.0.0"

    def matchtask(self, task, file=None):
        action = task.get("action", {})
        module = action.get("__ansible_module__", "")
        return module == "shell"

