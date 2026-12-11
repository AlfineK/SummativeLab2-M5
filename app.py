from flask import Flask,make_response,jsonify,request
from flask_migrate import Migrate
from models import db,Excercise,Workout



app=Flask(__name__)


app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///database.sqlite3"
app.config["SQLALCHEMY_ECHO"] = True

db.init_app(app)

migrate=Migrate(app,db)


@app.route('/')
def home():
    return make_response(jsonify({"message":"Welcome to Workouts API"}))


@app.route('/workouts',methods=['GET'])
def get_workout():
    workouts=Workout.query.all()
    workout_data=[workout.to_dict() for workout in workouts]
    return make_response(jsonify(workout_data)),200



if __name__=="__main__":
    app.run(port=5000,debug=True)


