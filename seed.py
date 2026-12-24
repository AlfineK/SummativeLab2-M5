from datetime import date

from app import app
from models import Exercise, Workout, WorkoutExercises, db


EXERCISES = [
    ("Push-ups", "Strength", False),
    ("Squats", "Strength", False),
    ("Running", "Cardio", False),
    ("Jump Rope", "Cardio", True),
    ("Plank", "Core", False),
    ("Dumbbell Rows", "Strength", True),
    ("Cycling", "Cardio", True),
]

WORKOUTS = [
    (date(2026, 12, 1), "Full-body strength session"),
    (date(2026, 12, 3), "Easy cardio and core work"),
    (date(2026, 12, 5), "Upper-body focused workout"),
    (date(2026, 12, 8), "Leg and cardio session"),
    (date(2026, 12, 10), "Morning core routine"),
    (date(2026, 12, 12), "Endurance and conditioning"),
]

WORKOUT_EXERCISES = [
    (date(2026, 12, 1), "Push-ups", 12, 3, 60),
    (date(2026, 12, 1), "Squats", 15, 4, 90),
    (date(2026, 12, 1), "Plank", None, 3, 45),
    (date(2026, 12, 3), "Running", None, None, 1200),
    (date(2026, 12, 3), "Jump Rope", None, None, 600),
    (date(2026, 12, 3), "Plank", None, 3, 60),
    (date(2026, 12, 5), "Push-ups", 10, 4, 75),
    (date(2026, 12, 5), "Dumbbell Rows", 12, 3, 80),
    (date(2026, 12, 8), "Squats", 12, 4, 100),
    (date(2026, 12, 8), "Running", None, None, 1800),
    (date(2026, 12, 10), "Plank", None, 4, 75),
    (date(2026, 12, 10), "Push-ups", 8, 3, 50),
    (date(2026, 12, 12), "Cycling", None, None, 2400),
    (date(2026, 12, 12), "Jump Rope", None, None, 900),
]


def seed_database():
    db.create_all()

    for exercise_name, category, equipment_needed in EXERCISES:
        exercise = Exercise.query.filter_by(exercise_name=exercise_name).first()
        if exercise is None:
            exercise = Exercise(
                exercise_name=exercise_name,
                category=category,
                equipment_needed=equipment_needed,
            )
            db.session.add(exercise)

    db.session.flush()

    for workout_date, notes in WORKOUTS:
        workout = Workout.query.filter_by(date=workout_date, notes=notes).first()
        if workout is None:
            db.session.add(Workout(date=workout_date, notes=notes))

    db.session.flush()

    for workout_date, exercise_name, reps, sets, duration_seconds in WORKOUT_EXERCISES:
        workout = Workout.query.filter_by(date=workout_date).first()
        exercise = Exercise.query.filter_by(exercise_name=exercise_name).first()

        if workout is None or exercise is None:
            continue

        existing = WorkoutExercises.query.filter_by(
            workout_id=workout.id,
            exercise_id=exercise.id,
        ).first()
        if existing is None:
            db.session.add(
                WorkoutExercises(
                    workout=workout,
                    exercise=exercise,
                    reps=reps,
                    sets=sets,
                    duration_seconds=duration_seconds,
                )
            )

    db.session.commit()


if __name__ == "__main__":
    with app.app_context():
        seed_database()
        print(
            "Seed complete: "
            f"{Exercise.query.count()} exercises, "
            f"{Workout.query.count()} workouts, "
            f"{WorkoutExercises.query.count()} workout-exercise records"
        )
