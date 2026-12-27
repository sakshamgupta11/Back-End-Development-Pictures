from . import app
import os
import json
from flask import jsonify, request, make_response

SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
json_url = os.path.join(SITE_ROOT, "data", "pictures.json")

with open(json_url, "r") as file:
    data: list = json.load(file)


######################################################################
# RETURN HEALTH OF THE APP
######################################################################

@app.route("/health")
def health():
    return jsonify(dict(status="OK")), 200


######################################################################
# COUNT THE NUMBER OF PICTURES
######################################################################

@app.route("/count")
def count():
    return jsonify(length=len(data)), 200


######################################################################
# GET ALL PICTURES
######################################################################

@app.route("/picture", methods=["GET"])
def get_pictures():
    return jsonify(data), 200


######################################################################
# GET A PICTURE
######################################################################

@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    for picture in data:
        if picture["id"] == id:
            return jsonify(picture), 200

    return jsonify({"message": "Picture not found"}), 404


######################################################################
# CREATE A PICTURE
######################################################################

@app.route("/picture", methods=["POST"])
def create_picture():
    new_picture = request.get_json()

    if not new_picture or "id" not in new_picture:
        return jsonify({"message": "Invalid input"}), 400

    for picture in data:
        if picture["id"] == new_picture["id"]:
            return make_response(
                jsonify({
                    "Message": f"picture with id {new_picture['id']} already present"
                }),
                302
            )

    data.append(new_picture)

    return jsonify(new_picture), 201


######################################################################
# UPDATE A PICTURE
######################################################################

@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    updated_picture = request.get_json()

    if not updated_picture:
        return jsonify({"message": "Invalid input"}), 400

    for index, picture in enumerate(data):
        if picture["id"] == id:
            updated_picture["id"] = id
            data[index] = updated_picture
            return jsonify(updated_picture), 200

    return jsonify({"message": "Picture not found"}), 404


######################################################################
# DELETE A PICTURE
######################################################################

@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    for picture in data:
        if picture["id"] == id:
            data.remove(picture)
            return "", 204

    return jsonify({"message": "Picture not found"}), 404
