# Testing

Tests use **pytest**. It's Python's version of Jest.

## Run the tests

From `~/Coding/sped-hub`, with Postgres running:

```
.venv/bin/python -m pytest
```

That's it. No need to start the API first, and no need to reset the database.

- If your venv is active (`source .venv/bin/activate`), plain `pytest` also works.
- Always run from the project folder. `conftest.py` and the `.sql` files are found from there.

### Useful extras

| Command | What it does | Jest version |
|---|---|---|
| `.venv/bin/python -m pytest -v` | One line per test, with its name and PASSED/FAILED | `--verbose` |
| `.venv/bin/python -m pytest -x` | Stop at the first failure | `--bail` |
| `.venv/bin/python -m pytest -k students` | Only tests whose name contains "students" | `-t students` |
| `.venv/bin/python -m pytest tests/test_students.py` | Only one file | `npx jest students.test` |
| `.venv/bin/python -m pytest -s` | Show your `print()` output (hidden by default) | (Jest shows it by default) |

## Reading the output

```
tests/test_students.py ..F                     [100%]
```

- Each `.` is a passing test. `F` is a failure. `E` is an error (the test couldn't even run, often a fixture or import problem).
- The last line sums it up: `2 passed, 1 failed in 0.40s`.
- For a failure, scroll up to the section with the test's name. The line starting with `>` is the line that failed, and the line starting with `E` says why (for example `assert 404 == 200`: you got 404, the test expected 200).

## How it's set up

| File | Job | Jest version |
|---|---|---|
| `conftest.py` (project root) | Setup that runs before tests. pytest finds it on its own, you never import it | `jest.setup.js` |
| `tests/test_*.py` | The tests. pytest only finds files named `test_something.py` | `*.test.ts` |
| `requirements.txt` | Lists pytest and the other packages | `package.json` dependencies |

### What `conftest.py` does

1. Sets `DATABASE_URL` to `dbname=sped_hub_test`, so the app connects to the test database instead of your real one. This line must come **before** `from db import get_conn`, because `config.py` reads the variable the moment it's imported.
2. Defines a fixture, `reset_database`, marked `@pytest.fixture(autouse=True)`. `autouse=True` means it runs before **every** test, like Jest's `beforeEach`. It runs `schema.sql` then `seed.sql`, so every test starts with the same seed data. A test that deletes Jeff can't break the next test.

## Writing a test

A test is a function whose name starts with `test_`. It uses `assert` to check something.

```python
def test_uses_test_database():
    assert CONNECTION_STRING == "dbname=sped_hub_test"
```

| pytest | Jest |
|---|---|
| `def test_something():` | `test("something", () => {` |
| `assert x == 5` | `expect(x).toBe(5)` |
| `assert x is None` | `expect(x).toBeNull()` |
| `assert "name" in body` | `expect(body).toHaveProperty("name")` |
| `assert len(items) == 2` | `expect(items).toHaveLength(2)` |

No `describe` blocks are needed. The file groups the tests.

### Testing an endpoint

FastAPI's `TestClient` sends fake requests to your app without starting a server. It's like supertest.

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_list_goal_categories():
    response = client.get("/goal-categories")
    assert response.status_code == 200
    assert len(response.json()) == 3
```

- `client.get(url)`, `client.post(url, json={...})`, `client.patch(...)`, `client.delete(...)`
- `response.status_code` is the number (200, 201, 204, 404, 422)
- `response.json()` is the body as a Python list or dict

A good test checks what you used to check by hand in /docs: the status code and one or two things in the body. Use the seed data in [Database](database.md#seed-data-at-a-glance) to know what to expect (for example: teacher 2 has 2 students; Annie's id 3 gives 404).

## Gotchas

- **`connection refused`:** Postgres isn't running. `brew services start postgresql@17`.
- **`no tests ran`:** the file or function name doesn't start with `test_`.
- **`ModuleNotFoundError: No module named 'main'`** (or `db`, `config`): you ran pytest from the wrong folder. `cd ~/Coding/sped-hub` first.
- **`python` uses the wrong Python** (missing packages): use `.venv/bin/python` instead, or activate the venv first. `!` commands in Claude Code don't have the venv active.
- **A lone `@pytest.fixture` with nothing under it** gives a SyntaxError for the whole file. A decorator always needs a function right under it.
- **Tests and /docs show different data:** expected. Tests use `sped_hub_test`, the API uses `sped_hub`.
