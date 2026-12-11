from flask import Flask, render_template
from config import Config
from database import db
import models
from models import Role

app=Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
with app.app_context():
    db.create_all()

    roles = ['Admin', 'Teacher', 'Student']

    for role_name in roles:
        existing_role = Role.query.filter_by(
            role_name=role_name
        ).first()

        if not existing_role:
            new_role = Role(role_name=role_name)
            db.session.add(new_role)

    db.session.commit()
@app.route("/")
def home():
    return render_template("index.html")

if __name__=="__main__":
    app.run()
