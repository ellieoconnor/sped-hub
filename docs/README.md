# SpEd Hub docs

How-to pages for working on SpEd Hub. Each page is a cheat sheet: commands first, explanations after. Written so they can be copied into a GitHub wiki later (one file = one wiki page).

| Page | Use it when |
|---|---|
| [Database](database.md) | You need to start Postgres, get into `sped_hub` or `sped_hub_test`, or reset the data |
| [Testing](testing.md) | You want to run the tests, read pytest output, or write a new test |
| [Python for JS devs](python-for-js-devs.md) | A piece of Python syntax looks strange and you want the JS version |

The project README (`../README.md`) covers starting the API.

## The 30-second restart

Coming back after a break? From `~/Coding/sped-hub`:

```
brew services start postgresql@17
source .venv/bin/activate
fastapi dev main.py
```

Then open <http://127.0.0.1:8000/docs>. To run the tests instead of the API: `.venv/bin/python -m pytest`.
