# 🚀 IoT Panel – Django REST Backend

A production-ready backend service for managing **Customers**, **Devices**, and **Telemetry Data** in an IoT platform.

Built with Django and Django REST Framework, documented with OpenAPI (Swagger), and structured following clean backend development practices.

---

# 📌 Features

- RESTful APIs for Customers & Devices
- Telemetry ingestion endpoint
- API filtering support (django-filter)
- Interactive API documentation (Swagger / OpenAPI)
- Admin panel
- Clean project structure
- Ready for PostgreSQL migration
- Easy production upgrade

---

# 🛠 Tech Stack

- Python 3.10+
- Django
- Django REST Framework (DRF)
- drf-spectacular (OpenAPI / Swagger)
- django-filter
- SQLite (default database)

---

# 📂 Project Structure

```
iot-panel/
│
├── A/                  # Django project settings
│   └── settings.py
│
├── core/               # Main application
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── manage.py
└── requirements.txt
```

---

# ⚡ Full Setup Guide (Step-by-Step)

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/Parsarahimi8/iot-panel.git
cd iot-panel
```

---

## 2️⃣ Create Virtual Environment

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

---

## 3️⃣ Upgrade pip

```bash
python -m pip install --upgrade pip
```

---

## 4️⃣ Install Dependencies

If `requirements.txt` exists:

```bash
pip install -r requirements.txt
---

## 5️⃣ Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 6️⃣ Create Superuser (Admin Access)

```bash
python manage.py createsuperuser
```

Follow the prompts to create username & password.

---

## 7️⃣ Run Development Server

```bash
python manage.py runserver
```

Server will start at:

```
http://127.0.0.1:8000/
```

---

# 🌐 Available Endpoints

### 🔐 Admin Panel
```
http://127.0.0.1:8000/admin/
```

### 📘 Swagger UI
```
http://127.0.0.1:8000/swagger/
```

### 📄 docs API
```
http://127.0.0.1:8000/docs/
```

### 📂 API Base URL
```
http://127.0.0.1:8000/api/
```

---

# 🧪 Development Notes

- Always activate virtual environment before running commands
- Default database is SQLite
- For production:
  - Set `DEBUG = False`
  - Configure `ALLOWED_HOSTS`
  - Use environment variables for secrets
  - Use PostgreSQL

---

# 👨‍💻 Author

Developed by Parsa Rahimi  
GitHub: https://github.com/Parsarahimi8
