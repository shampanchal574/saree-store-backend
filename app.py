from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Saree(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    price = db.Column(db.Integer)
    image = db.Column(db.String(300))

@app.before_first_request
def create_tables():
    db.create_all()

@app.route("/sarees")
def get_sarees():
    sarees = Saree.query.all()
    return jsonify([
        {
            "name": s.name,
            "price": s.price,
            "image": s.image
        } for s in sarees
    ])

@app.route("/add", methods=["POST"])
def add_saree():
    data = request.json
    saree = Saree(
        name=data["name"],
        price=data["price"],
        image=data["image"]
    )
    db.session.add(saree)
    db.session.commit()
    return {"message": "Saree added"}

if __name__ == "__main__":
    app.run()
