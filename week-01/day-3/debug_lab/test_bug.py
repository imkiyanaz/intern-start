from env_check import check_version, in_virtualenv

assert check_version("3.14.0") == "ok"

assert "uv python install 3.14" in check_version("3.8.10")

assert in_virtualenv("/home/sara/proj/.venv", "/usr")

assert not in_virtualenv("/usr", "/usr")

print("All tests passed!")