
from flask import Flask, jsonify, request

app = Flask(__name__)

#json data
todos = [
    {"id": 1, "title": "Learn Flask", "done": False},
    {"id": 2, "title": "Build a Todo API", "done": False},
    {"id": 3, "title": "Run the app", "done": False}
]

#  Get all todos
@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)

#Get one todo
@app.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if todo:
        return jsonify(todo)
    return jsonify({"error": "Todo not found"}), 404

#Create a new todo
@app.route('/todos', methods=['POST'])
def create_todo():
    data = request.get_json()
    new_id = max(t["id"] for t in todos) + 1 if todos else 1
    new_todo = {"id": new_id, "title": data["title"], "done": False}
    todos.append(new_todo)
    return jsonify(new_todo), 201

#Update a todo
@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if not todo:
        return jsonify({"error": "Todo not found"}), 404
    data = request.get_json()
    todo["title"] = data.get("title", todo["title"])
    todo["done"] = data.get("done", todo["done"])
    return jsonify(todo)

#Delete a todo
@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    global todos
    todos = [t for t in todos if t["id"] != todo_id]
    return jsonify({"message": "Todo deleted"})

if __name__ == '__main__':
    app.run(debug=True)
