from datetime import date, timedelta

from app import app
from models import Excercise, Workout, WorkoutExcercises, db


def seed_database():
    """Replace existing data with valid seed records for every model."""
    with app.app_context():
        WorkoutExcercises.query.delete()
        Workout.query.delete()
        Excercise.query.delete()

        exercises = [
            Excercise(
                excercise_name="Push-Up",
                category="Strength",
                equipment_needed=False,
            ),
            Excercise(
                excercise_name="Goblet Squat",
                category="Strength",
                equipment_needed=True,
            ),
            Excercise(
                excercise_name="Running",
                category="Cardio",
                equipment_needed=False,
            ),
            Excercise(
                excercise_name="Plank",
                category="Core",
                equipment_needed=False,
            ),
        ]
        db.session.add_all(exercises)
        db.session.flush()

        workouts = [
            Workout(
                workout_date=date.today(),
                notes="Full-body strength session",
            ),
            Workout(
                workout_date=date.today() - timedelta(days=1),
                notes="Cardio and core",
            ),
            Workout(
                workout_date=date.today() - timedelta(days=3),
                notes="Recovery session",
            ),
        ]
        db.session.add_all(workouts)
        db.session.flush()

        workout_exercises = [
            WorkoutExcercises(
                workout_id=workouts[0].id,
                exercise_id=exercises[0].id,
                reps=12,
                sets=3,
                duration_seconds=300,
            ),
            WorkoutExcercises(
                workout_id=workouts[0].id,
                exercise_id=exercises[1].id,
                reps=10,
                sets=3,
                duration_seconds=360,
            ),
            WorkoutExcercises(
                workout_id=workouts[1].id,
                exercise_id=exercises[2].id,
                reps=None,
                sets=None,
                duration_seconds=1200,
            ),
            WorkoutExcercises(
                workout_id=workouts[1].id,
                exercise_id=exercises[3].id,
                reps=None,
                sets=3,
                duration_seconds=180,
            ),
            WorkoutExcercises(
                workout_id=workouts[2].id,
                exercise_id=exercises[3].id,
                reps=None,
                sets=2,
                duration_seconds=120,
            ),
        ]
        db.session.add_all(workout_exercises)
        db.session.commit()

        return {
            "excercises": len(exercises),
            "workouts": len(workouts),
            "workoutexcercises": len(workout_exercises),
        }


if __name__ == "__main__":
    counts = seed_database()
    print(
        "Seeded "
        f"{counts['excercises']} exercises, "
        f"{counts['workouts']} workouts, "
        f"and {counts['workoutexcercises']} workout exercises."
    )
