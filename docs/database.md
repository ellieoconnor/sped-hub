# Database

## You have two databases

| Database | Used by | What's in it |
|---|---|---|
| `sped_hub` | The API (`fastapi dev main.py`) and /docs | Your seed data plus anything you added by hand in /docs |
| `sped_hub_test` | pytest only | Seed data, wiped and reloaded before every test |

They have the same tables (both built from `schema.sql`). Changing one never touches the other.

**How the app picks one:** `config.py` reads the `DATABASE_URL` environment variable. If it isn't set, it uses `dbname=sped_hub`. `conftest.py` sets it to `dbname=sped_hub_test` before anything else loads, so tests never touch your real data.

## Start Postgres

Postgres has to be running before the API, the tests, or psql will work.

```
brew services start postgresql@17
```

If you see `connection refused` anywhere, this is the fix.

Other service commands: `brew services stop postgresql@17`, `brew services list` (shows if it's running).

## Get into a database (psql)

From any folder:

```
psql sped_hub
```

or for the test database:

```
psql sped_hub_test
```

You're in when the prompt changes to `sped_hub=#` (or `sped_hub_test=#`). The prompt tells you which database you're in.

If `psql` gives `command not found`, use the full path: `/opt/homebrew/opt/postgresql@17/bin/psql sped_hub`.

### Inside psql

| Type this | What it does |
|---|---|
| `\dt` | List all tables |
| `\d students` | Show one table's columns, types, and constraints |
| `SELECT * FROM students;` | Any SQL. **Must end with `;`** |
| `\x` | Toggle vertical display (easier to read wide rows) |
| `q` | Close a long result that filled the screen |
| `\q` | Quit psql, back to your normal terminal |

## Reset a database

Run from `~/Coding/sped-hub` (the `.sql` files live there). Always schema first, then seed.

**Real database:**

```
psql sped_hub -f schema.sql
psql sped_hub -f seed.sql
```

**Test database:** you don't need to. The pytest fixture in `conftest.py` does this before every test. If you ever want to do it by hand, it's the same two commands with `sped_hub_test`.

- `schema.sql` drops every table and creates it again, empty.
- `seed.sql` fills the tables with the fake teachers, students, goals, scores, and goal bank rows.

## Create a database from scratch

Only needed on a new computer, or if one gets dropped.

```
createdb sped_hub
createdb sped_hub_test
```

Then reset it (section above).

## Seed data at a glance

| Table | Rows |
|---|---|
| teachers | 1 Pelton (no students), 2 Duncan (the "logged-in" teacher), 3 Chang |
| students | 1 Jeff, 2 Garrett (Duncan's), 3 Annie (Chang's: use for 404 tests) |
| goal_categories | 1 Reading/Comprehension, 2 Math/Computation, 3 Behaviour/On-task |
| student_goals | 1 and 2 for Jeff, 3 for Annie. Garrett has none |
| scores | 1 to 3 on goal 1, 4 on goal 2, 5 on goal 3 |
| goal_bank | 1 to 3 stock, 4 Duncan's, 5 Chang's |

The API always acts as teacher 2 (`CURRENT_TEACHER_ID` in `config.py`) until login exists.

## Gotchas

- **psql waits at a `-#` prompt:** you forgot the `;`. Type just `;` and press Enter. Don't retype the query. (`\r` clears it instead.)
- **SQL in zsh gives `command not found`:** you're in the normal terminal, not psql. Run `psql sped_hub` first.
- **`-f schema.sql` says "No such file":** you're not in `~/Coding/sped-hub`. `cd` there first.
- **Seed fails with a duplicate or foreign key error:** run `schema.sql` first, then `seed.sql`.
