# Task Manager (Flask + SQLite + HTML/CSS/JS)

A full-stack mini project with Flask backend APIs and a vanilla JavaScript frontend using fetch.

## Features
- Add task
- View all tasks
- Mark task completed
- Delete task

## Task Schema
Each task contains:
- `id`
- `title`
- `description`
- `status` (`pending` or `completed`)

## Project Structure
```text
task_manager/
   app.py
   database.py
   models.py
   routes.py
   requirements.txt
   Procfile
   static/
      script.js
      style.css
   templates/
      index.html
   database/
      tasks.db
```

## Run Locally (Testing + Debugging)
1. Create and activate a virtual environment.
2. Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```
3. Run the project:
  ```bash
  python app.py
  ```
4. Open:
  - `http://127.0.0.1:5000`

Note:
- If you were given `pip install requirements.txt`, use `pip install -r requirements.txt`.

## API Endpoints
- `GET /tasks`
- `POST /tasks`
- `PUT /tasks/<id>`
- `DELETE /tasks/<id>`

## Logging and Error Debugging
- API calls are logged from `app.py` using Flask `before_request`.
- Route-level operations and failures are logged in `routes.py`.
- Exceptions are printed clearly with stack traces in terminal logs (`logger.exception`).
- API error responses return readable error JSON.

## curl API Tests
Use these from a second terminal while the app is running.

1. Get all tasks
```bash
curl -X GET http://127.0.0.1:5000/tasks
```

2. Create task
```bash
curl -X POST http://127.0.0.1:5000/tasks \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Learn Flask\",\"description\":\"Build task manager\",\"status\":\"pending\"}"
```

3. Update task (mark completed)
```bash
curl -X PUT http://127.0.0.1:5000/tasks/1 \
  -H "Content-Type: application/json" \
  -d "{\"status\":\"completed\"}"
```

4. Delete task
```bash
curl -X DELETE http://127.0.0.1:5000/tasks/1
```

## Endpoint Test Guide
1. Test `POST /tasks`: create a new task and confirm response contains `id`.
2. Test `GET /tasks`: verify created task appears in the list.
3. Test `PUT /tasks/<id>`: change `status` to `completed` and verify response.
4. Test `DELETE /tasks/<id>`: remove task and confirm success message.
5. Test invalid payloads (for debugging):
  - Empty title in POST
  - Invalid status (example: `done`)
  - Non-existing task id for PUT/DELETE

## Deployment Support

### 1. Localhost
```bash
pip install -r requirements.txt
python app.py
```

### 2. Render
1. Push project to GitHub.
2. In Render, create a new Web Service and connect your repo.
3. Configure:
  - Build command: `pip install -r requirements.txt`
  - Start command: `gunicorn app:app`
4. Deploy.

### 3. Railway
1. Push project to GitHub.
2. Create new Railway project from GitHub repo.
3. Railway auto-detects Python; ensure start command is:
  - `gunicorn app:app`
4. Deploy and open the provided URL.

### 4. Heroku
1. Install Heroku CLI and login.
2. Initialize git if needed and commit files.
3. Create Heroku app:
  ```bash
  heroku create
  ```
4. Ensure `Procfile` exists with:
  - `web: gunicorn app:app`
5. Push to Heroku:
  ```bash
  git push heroku main
  ```
6. Open app:
  ```bash
  heroku open
  ```

## Environment Notes
- Local SQLite file is created at `database/tasks.db` automatically.
- For production-scale systems, consider moving from SQLite to PostgreSQL.
