from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage for users
users = {}

# GET all users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)

# GET single user by ID
@app.route("/users/<user_id>", methods=["GET"])
def get_user(user_id):
    user = users.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)

# POST - create new user
@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    user_id = str(len(users) + 1)
    users[user_id] = data
    return jsonify({"message": "User created", "user_id": user_id}), 201

# PUT - update user
@app.route("/users/<user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    data = request.get_json()
    users[user_id] = data
    return jsonify({"message": "User updated"})

# DELETE - delete user
@app.route("/users/<user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    del users[user_id]
    return jsonify({"message": "User deleted"})

if __name__ == "__main__":
    app.run(debug=True)
