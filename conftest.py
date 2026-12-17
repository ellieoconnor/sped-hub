import os
import pytest

os.environ["DATABASE_URL"] = "dbname=sped_hub_test"
from db import get_conn

@pytest.fixture(autouse=True)
def reset_database():
    with get_conn() as conn:
        conn.execute(open("schema.sql").read())
        conn.execute(open("seed.sql").read())

# Hints for yours (in conftest.py, below the os.environ line):
#  - Read a file into a string: open("schema.sql").read(). Paths are relative to where you run pytest,
#    which is the project root, so that's fine.
#  - Run it with get_conn() from db.py, the same way your routers do: with get_conn() as conn: then
#    conn.execute(...). Do the same for seed.sql, schema first.
#  - Without %s parameters, psycopg lets one execute run a whole file of statements.
#  - Import get_conn below the os.environ line, or it would connect to the wrong database.

#  Done when you can check this by hand:
#  1. In psql sped_hub_test, run DELETE FROM scores;.
#  2. Run pytest and see 1 passed.
#  3. Run SELECT count(*) FROM scores; and see 5 again, because the fixture reseeded it.