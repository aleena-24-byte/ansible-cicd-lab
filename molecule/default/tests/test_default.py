"""Developer-defined, read-only regression tests for container state."""


def test_baseline_directory_exists(host):
    directory = host.file("/tmp/ansible-ci-lab")
    assert directory.is_directory
    assert directory.mode == 0o755


def test_expected_configuration_exists(host):
    config = host.file("/tmp/ansible-ci-lab/validation.conf")
    assert config.is_file
    assert config.mode == 0o644


def test_baseline_content_has_not_regressed(host):
    contents = host.file("/tmp/ansible-ci-lab/validation.conf").content_string
    assert "pipeline=ready" in contents.splitlines()
    assert "regression=enabled" in contents.splitlines()

def test_configuration_file_not_empty(host):
    config = host.file("/tmp/ansible-ci-lab/validation.conf")

    assert config.size > 0

