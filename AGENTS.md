# AGENTS.md

## Cursor Cloud specific instructions

This is a single-file Python 3 Address Book application (`main.py`) with no external dependencies — it uses only the standard library (`collections.UserDict`).

### Running
```bash
python3 main.py
```
The `__main__` block exercises all CRUD operations and error handling, printing results to stdout.

### Linting
No linting config is committed. `ruff check main.py` can be used for quick lint checks (install via `pip3 install ruff` if not present).

### Testing
There are no automated tests in the repository. Validation is done by running the script and checking stdout output.
