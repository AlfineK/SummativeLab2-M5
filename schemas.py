from marshmallow import Schema,fields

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