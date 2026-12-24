from marshmallow import Schema,fields,post_load
from models import Workout,Exercise,WorkoutExercises
from datetime import date

class ExerciseSchema(Schema):
    id=fields.Int(dump_only=True)
    exercise_name=fields.String()
    category=fields.String()
    equipment_needed=fields.Boolean()


class WorkoutExercisesSchema(Schema):
    id=fields.Int(dump_only=True)
    reps=fields.Int()
    sets=fields.Int()
    duration_seconds=fields.Int()


class WorkoutSchema(Schema):
    id=fields.Int(dump_only=True)
    date=fields.Date()
    notes=fields.String()

    exercises=fields.List(fields.Nested(ExerciseSchema))
    workoutExercises=fields.List(fields.Nested(WorkoutExercisesSchema))


    # total_minutes=fields.Method("get_duration_minute",dump_only=True)


    # def get_duration_minute(self,workout):
    #     minutes=[workoutExcercise.duration_seconds for workoutExcercise in workout.workoutExcercises if workoutExcercise.duration_seconds in not None]
    #     if not minutes:
    #         return None
    #     return sum(minutes)

    #I tried this but kept on getting an error


class WorkoutCreateSchema(Schema):
    date=fields.Date(load_default=date.today)
    notes=fields.String()

    @post_load()
    def make_workout(self,data,**kwargs):
        return Workout(**data)


class ExerciseCreateSchema(Schema):
    exercise_name=fields.String(required=True)
    category=fields.String(required=True)
    equipment_needed=fields.Boolean()

    @post_load()
    def make_exercise(self,data,**kwargs):
        return Exercise(**data)


class WorkoutExercisesCreateSchema(Schema):
    reps=fields.Int()
    sets=fields.Int()
    duration_seconds=fields.Int(required=True)

    @post_load()
    def make_workout_exercises(self,data,**kwargs):
        return WorkoutExercises(**data)