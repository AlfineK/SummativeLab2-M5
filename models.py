from flask_sqlalchemy import SQLAlchemy
from datetime import date
from sqlalchemy.ext.associationproxy import  association_proxy

db=SQLAlchemy()


class Exercise(db.Model):
    __tablename__="exercises"
    id=db.Column(db.Integer,primary_key=True)
    exercise_name=db.Column(db.String(100),nullable=False)
    category=db.Column(db.String(50),nullable=False)
    equipment_needed=db.Column(db.Boolean,nullable=False,default=False)

    workoutexercises=db.relationship("WorkoutExercises",back_populates="exercise",cascade="all,delete-orphan")


    workouts=association_proxy(
        "workoutexercises",
        "workout",
        creator=lambda workout:WorkoutExercises(workout=workout)
    )


    



class Workout(db.Model):
    __tablename__="workouts"
    id=db.Column(db.Integer,primary_key=True)
    date=db.Column(db.Date,nullable=False,default=date.today)
    notes=db.Column(db.String)


    workoutexercises=db.relationship("WorkoutExercises",back_populates="workout",cascade="all,delete-orphan")
    

    exercises=association_proxy(
        "workoutexercises",
        "exercise",
        creator=lambda exercise:WorkoutExercises(exercise=exercise)
    )


class WorkoutExercises(db.Model):
    __tablename__="workoutexercises"
    id=db.Column(db.Integer,primary_key=True)
    workout_id=db.Column(db.Integer,db.ForeignKey("workouts.id",ondelete="CASCADE"),nullable=False)
    exercise_id=db.Column(db.Integer,db.ForeignKey("exercises.id",ondelete="CASCADE"),nullable=False)
    reps=db.Column(db.Integer)
    sets=db.Column(db.Integer)
    duration_seconds=db.Column(db.Integer,nullable=False)

    exercise=db.relationship("Exercise",back_populates="workoutexercises")
    workout=db.relationship("Workout",back_populates="workoutexercises")


    __table_args__=(
        db.UniqueConstraint(
            "workout_id",
            "exercise_id",
            name="uq_workout_exercise"
        ),
    )
      