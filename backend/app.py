from flask import Flask, request, jsonify
from flask_cors import CORS
import database

app = Flask(__name__)
CORS(app)

@app.route("/todos", methods=["GET"])
def get_todos():
    todos = database.get_all_todos()
    for todo in todos:
        todo["_id"] = str(todo["_id"])
    return jsonify(todos)

@app.route("/todos", methods=["POST"])
def create_todo():
    data = request.json
    todo_id = database.add_todo(data)
    return jsonify({"inserted_id": str(todo_id)}), 201

@app.route("/todos/<todo_id>", methods=["PUT"])
def update_todo(todo_id):
    data = request.json
    result = database.update_todo(todo_id, data)
    return jsonify({"modified_count": result.modified_count})

@app.route("/todos/<todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    result = database.delete_todo(todo_id)
    return jsonify({"deleted_count": result.deleted_count})

if __name__ == "__main__":
    app.run(debug=True)
