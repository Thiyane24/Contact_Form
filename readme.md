# Contact Form API

A full-stack contact form application built with **FastAPI**, **Pydantic**, and **SQLite**. Users can submit their name and email through an HTML form, and the data is stored in a local database via a REST API.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.14, FastAPI |
| Validation | Pydantic v2 + EmailStr |
| Database | SQLite (via sqlite3) |
| Frontend | HTML, CSS, Vanilla JavaScript |
| Server | Uvicorn |

---

## Features

- Submit a contact via a form (POST)
- List all contacts (GET)
- Fetch a single contact by ID (GET)
- Delete a contact (DELETE)
- Email format validation with Pydantic
- Duplicate email detection with 409 response
- CORS enabled for local frontend development
- Auto-generated interactive API docs via Swagger UI

---

## Project Structure

```
Contact_Form/
├── app.py          # FastAPI backend routes, models, database logic
├── index.html      # Contact form UI
├── script.js       # Fetch calls to the API
├── style.css       # Form styling
├── contacts.db     # SQLite database (auto-created on first run)
└── README.md
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/thiyane24/contact-form-api.git
cd contact-form-api
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

**Windows (PowerShell):**
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

**Mac / Linux:**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn "pydantic[email]"
```

### 4. Run the API

```bash
uvicorn app:app --reload
```

The API will be running at `http://127.0.0.1:8000`

### 5. Open the frontend

Open `index.html` directly in your browser. Fill in the form and submit data will be saved to the database.

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| GET | `/users` | Get all contacts |
| GET | `/users/{id}` | Get a single contact |
| POST | `/users` | Add a new contact |
| DELETE | `/users/{id}` | Delete a contact |

### POST `/users` — Request body

```json
{
  "fname": "Thiyane",
  "lname": "Xavier",
  "email": "thiyane@example.com"
}
```

### POST `/users` — Response

```json
{
  "status": "saved",
  "id": 1,
  "name": "Thiyane"
}
```

---

## Interactive Docs

FastAPI generates automatic documentation. With the server running, open:

```
http://127.0.0.1:8000/docs
```

You can test every endpoint directly from the browser no Postman needed.

---

## What I Learned

- Building a REST API from scratch with FastAPI
- Data validation and type safety with Pydantic
- Connecting a Python backend to a SQLite database
- Handling HTTP status codes correctly (201, 404, 409, 500)
- Connecting a vanilla JS frontend to a backend API using fetch
- Virtual environment setup and dependency management on Windows

---

## Author

**Thiyane** — Data Engineer | Mozambique  

[GitHub](https://github.com/thiyane24) · [LinkedIn](https://linkedin.com/in/thiyane-xavier)