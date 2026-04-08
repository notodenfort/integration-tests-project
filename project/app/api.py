from flask import Flask, request, jsonify

users = []

def create_app():
    app = Flask(__name__)

    @app.route("/users", methods=["POST"])
    def create_user():
        data = request.get_json()
        users.append(data)
        return jsonify(data), 201

    @app.route("/users", methods=["GET"])
    def list_users():
        return jsonify(users), 200

    return app