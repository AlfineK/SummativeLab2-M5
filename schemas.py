from marshmallow import Schema,fields,post_load
from models import Workout,Excercise
from datetime import date

class ExcerciseSchema(Schema):
    id=fields.Int(dump_only=True)
    excercise_name=fields.String()
    category=fields.String()
    equipment_needed=fields.Boolean()


class WorkoutExcercisesSchema(Schema):
    id=fields.Int(dump_only=True)
    reps=fields.Int()
    sets=fields.Int()
    duration_seconds=fields.Int()


class WorkoutSchema(Schema):
    id=fields.Int(dump_only=True)
    workout_date=fields.Date()
    notes=fields.String()

    excercises=fields.List(fields.Nested(ExcerciseSchema))
    workoutExcercises=fields.List(fields.Nested(WorkoutExcercisesSchema))


class WorkoutCreateSchema(Schema):
    workout_date=fields.Date(load_default=date.today)
    notes=fields.String()

    @post_load()
    def make_workout(self,data,**kwargs):
        return Workout(**data)


class ExcerciseCreateSchema(Schema):
    excercise_name=fields.String(required=True)
    category=fields.String(required=True)
    equipment_needed=fields.Boolean()

    @post_load()
    def make_excercise(self,data,**kwargs):
        return Excercise(**data)