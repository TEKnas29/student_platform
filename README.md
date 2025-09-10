# 📘 Student Platform API  

A simple **Flask-based REST API** for managing **Students** and their **Applications**.  
Supports PostgreSQL and SQLite (fallback).  

---

## 🚀 Features
- Students CRUD (create, read, update, delete)  
- Applications CRUD (linked to a student)  
- Auto-calculates **Highest Status** and **Highest Intake** per student  
- PostgreSQL with **Flask-Migrate** (schema migrations)  
- `.env` config for environment variables  

---

## 📂 Project Structure
```
student_platform/
│── app.py                  # Flask app factory + entrypoint
│── config.py               # Loads env vars
│── db.py                   # SQLAlchemy + Marshmallow init
│── models.py               # ORM models
│── schemas.py              # Marshmallow schemas
│── constants.py            # Status list + weights
│── utils.py                # Helpers (intake parser)
│── controllers/            # Routes (class-based)
│── services/               # Business logic (BaseService + custom)
│── migrations/             # Alembic migration scripts
│── requirements.txt
│── .env                    # Environment variables
│── README.md
```

---

## ⚙️ Setup

### 1️⃣ Clone & Install
```bash
git clone <your-repo-url>
cd student_platform
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

### 2️⃣ Configure Environment (.env)
Create a `.env` file:
```ini
# Database
POSTGRES_USER=studentuser
POSTGRES_PASSWORD=studentpass
POSTGRES_DB=studentdb
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

# Flask
DATABASE_URL=postgresql+psycopg2://studentuser:studentpass@localhost:5432/studentdb
SECRET_KEY=dev-secret
```

---

### 3️⃣ Run Migrations
```bash
export FLASK_APP=app:create_app   # Windows: $env:FLASK_APP="app:create_app"
flask db init      # first time only
flask db migrate -m "Initial migration"
flask db upgrade
```

---

### 4️⃣ Start Flask App
```bash
python app.py
```

API runs at: 👉 `http://127.0.0.1:8080`

---

## 📡 API Endpoints

### 👤 Students
- `POST /students` → Create student  
- `GET /students` → List students  
- `GET /students/<id>` → Get student  
- `PUT /students/<id>` → Update student  
- `DELETE /students/<id>` → Delete student  
- `GET /students/<id>/highest` → Get highest status + intake  

### 📝 Applications
- `POST /applications` → Create application  
- `GET /applications` → List applications  
- `GET /applications/<id>` → Get application  
- `PUT /applications/<id>` → Update application  
- `DELETE /applications/<id>` → Delete application  

---

## 🧪 Example (cURL)

Create Student:
```bash
curl -X POST http://127.0.0.1:5000/students   -H "Content-Type: application/json"   -d '{"name":"Alice","email":"alice@example.com","phone":"1234567890"}'
```

Create Application:
```bash
curl -X POST http://127.0.0.1:5000/applications   -H "Content-Type: application/json"   -d '{"student_id":1,"university_name":"Test Uni","program_name":"MSc CS","intake":"Jan 2026","status":"Offer Received"}'
```

Get Highest:
```bash
curl http://127.0.0.1:5000/students/1/highest
```

---

## 🛠️ Development Notes
- Status values are fixed (`Building Application`, `Offer Received`, etc.).  
- Tie-breaker for highest intake = earliest intake date.  
- Defaults to SQLite if no `DATABASE_URL` is set.  
