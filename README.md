# TaskFlow — Personal Task Manager

A lightweight full-stack task management application built with Python, Flask, SQLite and vanilla JavaScript.

## Features
- Create and delete tasks with Low, Medium or High priority.
- Mark tasks complete or pending.
- Filter tasks and view live progress counts.
- Store tasks persistently in SQLite.
- REST API with input validation, parameterized SQL and automated tests.

## Run locally
Requires Python 3.10+.

```bash
python -m venv .venv
```

Activate on Windows PowerShell: `.\.venv\Scripts\Activate.ps1` (macOS/Linux: `source .venv/bin/activate`).

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser. The database is created automatically.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## REST API

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | /api/tasks | List tasks |
| POST | /api/tasks | Create a task (`title`, `priority`) |
| PATCH | /api/tasks/<id> | Update completion (`done`: true/false) |
| DELETE | /api/tasks/<id> | Delete a task |

## Project structure

```text
app.py              Flask routes and SQLite logic
requirements.txt    Python dependencies
templates/          HTML interface
static/             CSS and JavaScript
tests/              API tests
```

## Scope and future improvements
This is a local, single-user portfolio demo. Authentication, task editing, due dates and production deployment are possible extensions. Do not expose it publicly as-is.
