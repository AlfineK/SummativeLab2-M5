from flask_sqlalchemy import SQLAlchemy
from datetime import date
from sqlalchemy.ext.associationproxy import  association_proxy

db=SQLAlchemy()


class Excercise(db.Model):
    __tablename__="excercises"
    id=db.Column(db.Integer,primary_key=True)
    excercise_name=db.Column(db.String(100),nullable=False)
    category=db.Column(db.String(50),nullable=False)
    equipment_needed=db.Column(db.Boolean,nullable=False,default=False)

    workoutexcercises=db.relationship("WorkoutExcercises",back_populates="excercise",cascade="all,delete-orphan")


    workouts=association_proxy(
        "workoutexcercises",
        "workout",
        creator=lambda workout:WorkoutExcercises(workout=workout)
    )


    



class Workout(db.Model):
    __tablename__="workouts"
    id=db.Column(db.Integer,primary_key=True)
    workout_date=db.Column(db.Date,nullable=False,default=date.today)
    notes=db.Column(db.String)


    workoutexcercises=db.relationship("WorkoutExcercises",back_populates="workout",cascade="all,delete-orphan")
    

    excercises=association_proxy(
        "workoutexcercises",
        "excercise",
        creator=lambda excercise:WorkoutExcercises(excercise=excercise)
    )


class WorkoutExcercises(db.Model):
    __tablename__="workoutexcercises"
    id=db.Column(db.Integer,primary_key=True)
    workout_id=db.Column(db.Integer,db.ForeignKey("workouts.id",ondelete="CASCADE"),nullable=False)
    excercise_id=db.Column(db.Integer,db.ForeignKey("excercises.id",ondelete="CASCADE"),nullable=False)
    reps=db.Column(db.Integer)
    sets=db.Column(db.Integer)
    duration_seconds=db.Column(db.Integer,nullable=False)

    excercise=db.relationship("Excercise",back_populates="workoutexcercises")
    workout=db.relationship("Workout",back_populates="workoutexcercises")


    __table_args__=(
        db.UniqueConstraint(
            "workout_id",
            "excercise_id",
            name="uq_workout_excercise"
        ),
    )
      