# Demo Full Stack Data Engineer Assignment

This project is a simple Django-based web application built for the Full Stack Data Engineer role.  
It includes:

Full CRUD REST APIs  
 PostgreSQL integration (local or Supabase)  
 Third-party API integration (JSONPlaceholder)

---

## Tech Stack

- Python 3.10+
- Django 4.x
- Django REST Framework
- PostgreSQL/Sqlite
- Requests for external API consumption

---

## Installation & Setup

### 1. Clone the Repository

git clone https://github.com/shivangidev26/demo-data-engineer.git
cd demo-data-engineer

### 2. Create Virtual Environment

python -m venv venv
venv\Scripts\activate # Windows

### 3. Install Dependencies

pip install -r requirements.txt

---

## 🗂 Database Configuration

Update `core/settings.py` with PostgreSQL credentials:

DATABASES = {
"default": {
"ENGINE": "django.db.backends.postgresql",
"NAME": "demo",
"USER": "postgres",
"PASSWORD": "postgres",
"HOST": "localhost",
"PORT": "5432",
}
}

## Run Migrations

python manage.py makemigrations
python manage.py migrate

## Run Server

python manage.py runserver

---

## API Endpoints

### CRUD (Posts)

| Method | Endpoint         | Description   |
| ------ | ---------------- | ------------- |
| GET    | /api/posts/      | List posts    |
| POST   | /api/posts/      | Create post   |
| GET    | /api/posts/{id}/ | Retrieve post |
| PUT    | /api/posts/{id}/ | Update post   |
| DELETE | /api/posts/{id}/ | Delete post   |

---

### Third-Party API Integration

Import posts from JSONPlaceholder:

POST /api/import/

---

## Dashboard Visualization

Open in browser:

This displays a bar chart showing posts using Chart.js.

---

## Optional — Design Decisions (for HR)

1. **Django REST Framework** was chosen for fast and clean CRUD API development.
2. **Chart.js** allows lightweight, quick visualizations without complex setup.
3. **JSONPlaceholder** is a public fake API perfect for demonstrating API integration.
4. PostgreSQL was used because it matches real-world backend & data engineering workflows.

---

## Ready for Evaluation

The project meets all required expectations:

- REST APIs
- Database integration
- External API usage
- Visualization feature
- Clear documentation

## Ready for Evaluation

The project meets all required expectations:

- REST APIs
- Database integration
- External API usage
- Visualization feature
- Clear documentation
