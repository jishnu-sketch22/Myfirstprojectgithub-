# Virtual Classroom Application

A Python/FastAPI starter project for a virtual classroom internship task.

## Included features
- Teacher and student registration
- Login with hashed passwords and JWT access tokens
- Role-based API access
- Teacher classroom creation
- Student classroom enrollment
- Classroom assignments and file submissions
- Attendance recording and report API
- WebSocket classroom chat
- Simple browser dashboard
- Local camera preview and a local whiteboard drawing demo

## Important scope note
This is a working starter/MVP, not a production-ready full Zoom/Google Classroom replacement. Multi-user WebRTC video, synchronised whiteboard, recording storage/playback, deployment hardening and comprehensive tests are not fully implemented. The camera and whiteboard on the page are local browser demos.

## 1. Requirements
- Python 3.10+
- VS Code (recommended)
- SQLite (default; built into Python)
- Optional: MySQL Server 8+

## 2. Setup on Windows
Open a terminal in this project folder:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

The default `.env` uses SQLite, so you can run the project immediately. To use MySQL, edit `.env` and set:

```env
DATABASE_URL=mysql+pymysql://classroom_user:YOUR_URL_ENCODED_PASSWORD@localhost/classroom_db
SECRET_KEY=use-a-long-random-secret
```

If your password contains special characters, URL-encode them (for example, `@` becomes `%40`).

## 3. Run
```powershell
uvicorn app.main:app --reload
```
Open:
- App: http://127.0.0.1:8000
- API docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## 4. Suggested demo flow
1. Register a teacher account and log in.
2. Create a classroom; note its ID.
3. Log out and register a student account.
4. Log in as the student and join the classroom using its ID.
5. Open another browser session or browser profile to test chat with two users.
6. Log in as the teacher and create an assignment.
7. Use Swagger UI to test file submission and attendance endpoints.

## 5. Main API endpoints
- `POST /api/register`
- `POST /api/login`
- `GET /api/me`
- `POST /api/classrooms` (teacher)
- `GET /api/classrooms`
- `POST /api/classrooms/{classroom_id}/join` (student)
- `POST /api/classrooms/{classroom_id}/assignments` (teacher)
- `GET /api/classrooms/{classroom_id}/assignments`
- `POST /api/assignments/{assignment_id}/submit` (student; multipart file)
- `POST /api/classrooms/{classroom_id}/attendance` (teacher)
- `GET /api/classrooms/{classroom_id}/attendance` (teacher)
- `WS /ws/chat/{classroom_id}?token=JWT_TOKEN`

## Security and deployment notes
- Change `SECRET_KEY` before deployment.
- Keep `.env` private; never commit it.
- Use HTTPS in deployment.
- Add membership checks to every classroom-specific read/write endpoint before public deployment.
- Add file size/type validation, malware scanning and safe download routes before accepting real student uploads.
- Add database migrations (Alembic), tests, rate limiting, logging and backups before production use.
