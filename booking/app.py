from flask import Flask, render_template
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from .models import Hall

app = Flask(__name__)
engine = create_engine("sqlite:///booking.db")


@app.get("/")
def index():
    with Session(engine) as session:
        halls = session.scalars(select(Hall).order_by(Hall.id)).all()
        return render_template("index.html", halls=halls)
