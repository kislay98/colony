# jobs/ and agents/ hold task material and agent workspaces, not colony's tests. This is a conftest.py, not a
# pytest.ini: pytest run inside a workspace reads ini files from every folder above it (which the sandbox
# hides), but conftest.py files only from its own folder down.
collect_ignore = ["jobs", "agents"]
