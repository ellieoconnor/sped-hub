# Python for JS devs

The Python in this project, with the JavaScript/TypeScript it matches. Examples come from this codebase.

## Packages and the virtual environment

| Python | What it is | JS version |
|---|---|---|
| `.venv/` | The project's own Python and installed packages | `node_modules/` |
| `requirements.txt` | The list of packages | `package.json` dependencies |
| `.venv/bin/python -m pip install -r requirements.txt` | Install everything in the list | `npm install` |
| `.venv/bin/python -m pip install pytest` | Add one package | `npm install pytest` |
| `source .venv/bin/activate` | Makes plain `python` and `pytest` use the project's venv in this terminal | (no equivalent: npm uses `node_modules` automatically) |

Activating only lasts for that terminal window. Check with `which python`: it should end in `sped-hub/.venv/bin/python`. If in doubt, skip activating and type `.venv/bin/python` in full.

New computer: `python3 -m venv .venv`, then the install command above.

## Syntax

| Python | JS / TS |
|---|---|
| `from db import get_conn` | `import { getConn } from "./db"` |
| `import os` | `import * as os from "os"` |
| `def get_conn():` | `function getConn() {` |
| `def get_student(student_id: int):` | `function getStudent(studentId: number) {` |
| `return value` | `return value` |
| Indentation (4 spaces) | `{ }` |
| `None`, `True`, `False` | `null`, `true`, `false` |
| `# comment` | `// comment` |
| `"""multi-line string"""` | `` `multi-line string` `` |
| `if not student:` | `if (!student) {` |
| `x and y`, `x or y` | `x && y`, `x \|\| y` |

**Indentation is the code block.** There are no `{ }`. A line ending in `:` (`def`, `if`, `with`, `for`) starts a block, and everything indented under it belongs to it. Mixing 4 spaces and 2 spaces breaks it (`IndentationError`).

## Data

| Python | JS |
|---|---|
| dict: `{"name": "Jeff"}` | object: `{ name: "Jeff" }` (keys need quotes in Python) |
| `student["name"]` | `student.name` |
| list: `[1, 2, 3]` | array: `[1, 2, 3]` |
| `len(students)` | `students.length` |
| tuple: `(2, "Jeff")` | a fixed array you can't change |

**The one-item tuple trap:** `(goal_id,)` needs the comma. `(goal_id)` without it is just `goal_id` in brackets, and psycopg errors.

## Patterns you'll see

### `with ... as ...:`

```python
with get_conn() as conn:
    conn.execute("SELECT ...")
```

Opens something, gives it a name (`conn`), and cleans it up when the indented block ends. For a psycopg connection, "clean up" means commit (or roll back if an error happened) and close. JS version: `const conn = await getConn(); try { ... } finally { await conn.close(); }`.

### Decorators: `@something`

```python
@router.get("/{student_id}")
def get_student(student_id: int):
```

A decorator is a line starting with `@` right above a function. It registers or changes that function. `@router.get("/x")` above a function is like `router.get("/x", handler)` in Express. `@pytest.fixture(autouse=True)` registers the function as a fixture. A decorator must have a function directly under it.

### Raising errors

```python
raise HTTPException(status_code=404, detail="Student not found")
```

Like `throw`. FastAPI catches it and sends `{"detail": "Student not found"}` with status 404.

### Pydantic models

```python
class StudentCreate(BaseModel):
    first_name: str
    birth_date: date
    last_iep_date: date | None = None
```

Like a TypeScript interface that is also checked at runtime (similar to a zod schema). `date | None = None` means "a date or null, optional, defaults to null". Bad input gives a 422 automatically.

## Running Python

| Command | What it does |
|---|---|
| `.venv/bin/python try_db.py` | Run a file (`node try_db.js`) |
| `.venv/bin/python -m pytest` | Run a package's command (`npx pytest`) |
| `.venv/bin/python` | Open the interactive prompt (`node`). `exit()` to leave |
