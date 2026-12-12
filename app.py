from flask import Flask,make_response,jsonify,request
from flask_migrate import Migrate
from models import db,Excercise,Workout
from schemas import WorkoutSchema,WorkoutCreateSchema,ExcerciseSchema,ExcerciseCreateSchema,WorkoutExcercisesCreateSchema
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



@app.route('/excercises',methods=['GET'])
def get_excercises():
    excercises=Excercise.query.all()
    excercise_schema=ExcerciseSchema(many=True)
    excercises_data=excercise_schema.dump(excercises)

    if not excercises:
        return make_response(jsonify({"message":"no excercises found"})),400

    return make_response(jsonify(excercises_data)),200


@app.route('/excercises/<int:id>',methods=['GET'])
def get_excercise(id):
    excercise=Excercise.query.get(id)

    if not excercise:
        return make_response(jsonify({"message":"excercise not found"})),400
    
    excercise_data=ExcerciseSchema().dump(excercise)
    return make_response(jsonify(excercise_data)),200


@app.route('/excercises',methods=['POST'])
def create_excercise():
    data=request.get_json()

    try:
        excercise=ExcerciseCreateSchema().load(data)
        db.session.add(excercise)
        db.session.commit()

        excercise_data=ExcerciseSchema().dump(excercise)
        return make_response(jsonify(excercise_data)),201
    except ValidationError as error:
        return make_response(jsonify(error.messages)),400




@app.route('/excercises/<int:id>',methods=['DELETE'])
def delete_excercise(id):
    excercise=Excercise.query.get(id)
    if not excercise:
        return make_response(jsonify({"message":"excercise not found"})),400

    db.session.delete(excercise)
    db.session.commit()
    return make_response(jsonify({})),204


@app.route('/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises',methods=['POST'])
def create_workout_excercise():
    data=request.get_json()

    try:
        workout_excercises=WorkoutExcercisesCreateSchema().load(data)
        db.session.add(workout_excercises)
        db.session.commit()

        workout_excercises_data=ExcerciseSchema().dump(workout_excercises)
        return make_response(jsonify(workout_excercises_data)),201
    except ValidationError as error:
        return make_response(jsonify(error.messages)),400

    #really tried to make this post endpoint work but I couldnot fathom a way to make it work



if __name__=="__main__":
    app.run(port=5000,debug=True)


