from flask_sqlalchemy import SQLAlchemy
from datetime import date
# from sqlalchemy.ext.associationproxy import  association_proxy
db=SQLAlchemy()


class Excercise(db.Model):
    __tablename__="excercises"
    id=db.Column(db.Integer,primary_key=True)
    excercise_name=db.Column(db.String(100),nullable=False)
    category=db.Column(db.String(50),nullable=False)
    equipment_needed=db.Column(db.Boolean,nullable=False,default=False)




class Workout(db.Model):
    __tablename__="workouts"
    id=db.Column(db.Integer,primary_key=True)
    workout_date=db.Column(db.Date,nullable=False,default=date.today)
    notes=db.Column(db.Text)


class WorkoutExcercises(db.Model):
    __tablename__="workoutexcercises"
    id=db.Column(db.Integer,primary_key=True)
    workout_id=db.Column(db.Integer,db.ForeignKey("workouts.id",ondelete="CASCADE"),nullable=False)
    exercise_id=db.Column(db.Integer,db.ForeignKey("excercises.id",ondelete="CASCADE"),nullable=False)
    reps=db.Column(db.Integer)
    sets=db.Column(db.Integer)
    duration_seconds=db.Column(db.Integer,nullable=False)
      