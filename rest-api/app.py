from flask import Flask, request, jsonify

app = Flask( __name__)

# Temporary storage
users = []

# Home Route
@app.route("/")
def home():
    return "Flask API is working!"

# Create User (POST)
@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    users.append(data)
    return jsonify({"message": "User added", "user": data}), 201

# Get All Users (GET)
@app.route("/users", methods=["GET"])
def get_all_users():
    return jsonify(users), 200


if __name__== "__main__":
    app.run(debug=True)