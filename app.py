from flask import Flask,make_response,jsonify,request
from flask_migrate import Migrate
from models import db,Exercise,Workout
from schemas import WorkoutSchema,WorkoutCreateSchema,ExerciseSchema,ExerciseCreateSchema,WorkoutExercisesCreateSchema
from marshmallow import ValidationError



app=Flask(__name__)


app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///database.sqlite3"
app.config["SQLALCHEMY_ECHO"] = True

db.init_app(app)

migrate=Migrate(app,db)


@app.route('/')
def home():
    return make_response(jsonify({"message":"Welcome to Workouts API"}))


@app.route('/workouts',methods=['GET'])
def get_workouts():
    workouts=Workout.query.all()
    workout_schema=WorkoutSchema(many=True)
    workouts_data=workout_schema.dump(workouts)

    if not workouts:
        return make_response(jsonify({"message":"no workouts found"})),400

    return make_response(jsonify(workouts_data)),200


@app.route('/workouts/<int:id>',methods=['GET'])
def get_workout(id):
    workout=Workout.query.get(id)

    if not workout:
        return make_response(jsonify({"message":"workout not found"})),400
    
    workout_data=WorkoutSchema().dump(workout)
    return make_response(jsonify(workout_data)),200


@app.route('/workouts',methods=['POST'])
def create_workout():
    data=request.get_json()

    try:
        workout=WorkoutCreateSchema().load(data)
        db.session.add(workout)
        db.session.commit()

        workout_data=WorkoutSchema().dump(workout)
        return make_response(jsonify(workout_data)),201
    except ValidationError as error:
        return make_response(jsonify(error.messages)),400


@app.route('/workouts/<int:id>',methods=['DELETE'])
def delete_workout(id):
    workout=Workout.query.get(id)
    if not workout:
        return make_response(jsonify({"message":"workout not found"})),400

    db.session.delete(workout)
    db.session.commit()
    return make_response(jsonify({})),204



@app.route('/exercises',methods=['GET'])
def get_excercises():
    exercises=Exercise.query.all()
    exercise_schema=ExerciseSchema(many=True)
    exercises_data=exercise_schema.dump(exercises)

    if not exercises:
        return make_response(jsonify({"message":"no exercises found"})),400

    return make_response(jsonify(exercises_data)),200


@app.route('/exercises/<int:id>',methods=['GET'])
def get_excercise(id):
    exercise=Exercise.query.get(id)

    if not exercise:
        return make_response(jsonify({"message":"exercise not found"})),400
    
    exercise_data=ExerciseSchema().dump(exercise)
    return make_response(jsonify(exercise_data)),200


@app.route('/exercises',methods=['POST'])
def create_exercise():
    data=request.get_json()

    try:
        exercise=ExerciseCreateSchema().load(data)
        db.session.add(exercise)
        db.session.commit()

        exercise_data=ExerciseSchema().dump(exercise)
        return make_response(jsonify(exercise_data)),201
    except ValidationError as error:
        return make_response(jsonify(error.messages)),400




@app.route('/exercises/<int:id>',methods=['DELETE'])
def delete_exercise(id):
    exercise=Exercise.query.get(id)
    if not exercise:
        return make_response(jsonify({"message":"exercise not found"})),400

    db.session.delete(exercise)
    db.session.commit()
    return make_response(jsonify({})),204


@app.route('/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises',methods=['POST'])
def create_workout_excercise():
    data=request.get_json()

    try:
        workout_exercises=WorkoutExercisesCreateSchema().load(data)
        db.session.add(workout_exercises)
        db.session.commit()

        workout_exercises_data=ExerciseSchema().dump(workout_exercises)
        return make_response(jsonify(workout_exercises_data)),201
    except ValidationError as error:
        return make_response(jsonify(error.messages)),400

    #really tried to make this post endpoint work but I couldnot fathom a way to make it work



if __name__=="__main__":
    app.run(port=5000,debug=True)


