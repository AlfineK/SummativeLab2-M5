from datetime import date, timedelta

from app import app
from models import Excercise, Workout, WorkoutExcercises, db


SEED_DATE = date(2026, 12, 15)

EXERCISES = [
    {
        "excercise_name": "Push-Up",
        "category": "Strength",
        "equipment_needed": False,
    },
    {
        "excercise_name": "Goblet Squat",
        "category": "Strength",
        "equipment_needed": True,
    },
    {
        "excercise_name": "Running",
        "category": "Cardio",
        "equipment_needed": False,
    },
    {
        "excercise_name": "Plank",
        "category": "Core",
        "equipment_needed": False,
    },
    {
        "excercise_name": "Dead Bug",
        "category": "Core",
        "equipment_needed": False,
    },
]

WORKOUTS = [
    {
        "date": SEED_DATE,
        "notes": "Full-body strength session",
        "exercises": [
            ("Push-Up", {"reps": 12, "sets": 3, "duration_seconds": 300}),
            ("Goblet Squat", {"reps": 10, "sets": 3, "duration_seconds": 360}),
        ],
    },
    {
        "date": SEED_DATE - timedelta(days=1),
        "notes": "Cardio and core",
        "exercises": [
            ("Running", {"duration_seconds": 1200}),
            ("Plank", {"sets": 3, "duration_seconds": 180}),
        ],
    },
    {
        "date": SEED_DATE - timedelta(days=2),
        "notes": "Core stability",
        "exercises": [
            ("Plank", {"sets": 3, "duration_seconds": 150}),
            ("Dead Bug", {"reps": 10, "sets": 3, "duration_seconds": 240}),
        ],
    },
    {
        "date": SEED_DATE - timedelta(days=3),
        "notes": "Upper-body strength",
        "exercises": [
            ("Push-Up", {"reps": 15, "sets": 4, "duration_seconds": 360}),
            ("Plank", {"sets": 3, "duration_seconds": 180}),
        ],
    },
    {
        "date": SEED_DATE - timedelta(days=4),
        "notes": "Lower-body and core",
        "exercises": [
            ("Goblet Squat", {"reps": 12, "sets": 3, "duration_seconds": 420}),
            ("Dead Bug", {"reps": 12, "sets": 3, "duration_seconds": 240}),
        ],
    },
]


def seed_database():
    with app.app_context():
        exercises_by_name = {}
        for exercise_data in EXERCISES:
            exercise = Excercise.query.filter_by(
                excercise_name=exercise_data["excercise_name"]
            ).first()
            if exercise is None:
                exercise = Excercise(**exercise_data)
                db.session.add(exercise)
                db.session.flush()
            exercises_by_name[exercise.excercise_name] = exercise

        for workout_data in WORKOUTS:
            workout = Workout.query.filter_by(
                date=workout_data["date"],
                notes=workout_data["notes"],
            ).first()
            if workout is None:
                workout = Workout(
                    date=workout_data["date"],
                    notes=workout_data["notes"],
                )
                db.session.add(workout)
                db.session.flush()

            for exercise_name, details in workout_data["exercises"]:
                exercise = exercises_by_name[exercise_name]
                association = WorkoutExcercises.query.filter_by(
                    workout_id=workout.id,
                    excercise_id=exercise.id,
                ).first()
                if association is None:
                    db.session.add(
                        WorkoutExcercises(
                            workout_id=workout.id,
                            excercise_id=exercise.id,
                            **details,
                        )
                    )

        db.session.commit()
        return {
            "excercises": len(EXERCISES),
            "workouts": len(WORKOUTS),
            "workoutexcercises": sum(
                len(workout["exercises"]) for workout in WORKOUTS
            ),
        }


if __name__ == "__main__":
    counts = seed_database()
    print(
        "Seeded "
        f"{counts['excercises']} exercises, "
        f"{counts['workouts']} workouts, "
        f"and {counts['workoutexcercises']} workout exercises."
    )
