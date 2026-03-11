from flask import Flask, request, jsonify

from database.db import create_table
from services.validator import validate_data
from services.redundancy_checker import is_duplicate
from models.data_model import insert_data


app = Flask(__name__)

create_table()


@app.route("/")
def home():
    return "Data Redundancy Removal System Running"


@app.route("/add-data", methods=["POST"])
def add_data():

    data = request.json

    name = data.get("name")
    email = data.get("email")

    if not validate_data(name, email):
        return jsonify({"message": "Invalid Data"}), 400

    if is_duplicate(name, email):
        return jsonify({"message": "Duplicate Data Found"}), 409

    insert_data(name, email)

    return jsonify({"message": "Data Stored Successfully"}), 200


if __name__ == "__main__":
    app.run(debug=True)