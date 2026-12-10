from flask import Flask
from flask_migrate import Migrate
from models import db,Excercise,Workout



app=Flask(__name__)


app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///database.sqlite3"
app.config["SQLALCHEMY_ECHO"] = True

db.init_app(app)

migrate=Migrate(app,db)


