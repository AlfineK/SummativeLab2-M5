# Workouts API

A RESTful backend API built with **Flask**, **Flask-SQLAlchemy**, **Flask-Migrate**, and **Marshmallow** for tracking workouts, exercises, and exercise performance metrics (sets, reps, and duration).

---

## Tech Stack

* **Framework:** Flask
* **ORM & Migrations:** Flask-SQLAlchemy, Flask-Migrate (SQLite database)
* **Serialization & Validation:** Marshmallow

---

## Project Structure

```text
├── app.py          # Flask application setup and REST API route definitions
├── models.py       # SQLAlchemy database models and relationships
├── schemas.py      # Marshmallow schemas for serialization and input validation
├── seed.py         # Idempotent database seeding script with sample data
└── database.sqlite3 # SQLite database file (generated after migration/seeding)
```

## 1.Setup & Installation

Clone the repository and navigate to the project directory:

```bash
git clone <repository-url>
cd <project-folder>
```

## 2.Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate  
```

## 3.Install dependencies

```bash
pip install flask flask-sqlalchemy flask-migrate marshmallow
```

## 4.Initialize and apply database migrations

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

## 5.Seed the database with sample data

```bash
python seed.py
```

## 6.Run the development server

```bash
python app.py
```

The API will run at <http://127.0.0.1:5000>

### Data Models

* Workout (workouts): Tracks individual workout sessions with id, workout_date (defaults to current date), and notes.

* Excercise (excercises): Stores exercise definitions including id, excercise_name, category (e.g., Strength, Cardio, Core), and equipment_needed (boolean).

* WorkoutExcercises (workoutexcercises): Join table linking workouts and exercises with a unique constraint on (workout_id, excercise_id). Stores reps, sets, and duration_seconds (required), and cascades deletions from parent records.

## API Endpoints

### General

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health check / welcome message |

### Workouts

| Method | Endpoint | Description | Request Body (JSON) |
| :--- | :--- | :--- | :--- |
| `GET` | `/workouts` | Retrieve all workouts with nested exercises | — |
| `GET` | `/workouts/<id>` | Retrieve a single workout by ID | — |
| `POST` | `/workouts` | Create a new workout | `{"workout_date": "YYYY-MM-DD", "notes": "string"}` *(both optional)* |
| `DELETE` | `/workouts/<id>` | Delete a workout and its associated records | — |

### Exercises

| Method | Endpoint | Description | Request Body (JSON) |
| :--- | :--- | :--- | :--- |
| `GET` | `/excercises` | Retrieve all exercises | — |
| `GET` | `/excercises/<id>` | Retrieve a single exercise by ID | — |
| `POST` | `/excercises` | Create a new exercise | `{"excercise_name": "string", "category": "string", "equipment_needed": bool}` |
| `DELETE` | `/excercises/<id>` | Delete an exercise by ID | — |

### Workout Exercises

| Method | Endpoint | Description | Request Body (JSON) |
| :--- | :--- | :--- | :--- |
| `POST` | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Log an exercise inside a workout | `{"reps": int, "sets": int, "duration_seconds": int}` *(`duration_seconds` required)* |
