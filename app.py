from flask import Flask,make_response,jsonify,request
from flask_migrate import Migrate
from models import db,Excercise,Workout
from schemas import WorkoutSchema,WorkoutCreateSchema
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
        return make_response(jsonify({"message":"no workouts found"})),404

    return make_response(jsonify(workouts_data)),200


@app.route('/workouts/<int:id>',methods=['GET'])
def get_workout(id):
    workout=Workout.query.get(id)

    if not workout:
        return make_response(jsonify({"message":"workout not found"})),404
    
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


if __name__=="__main__":
    app.run(port=5000,debug=True)


