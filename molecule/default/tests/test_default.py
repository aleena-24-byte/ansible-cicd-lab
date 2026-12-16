def test_validation_file_exists(host):
    file = host.file("/tmp/molecule-test")

    assert file.exists
