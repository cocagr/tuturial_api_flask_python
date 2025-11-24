from flask import Flask, request, jsonify

app = Flask(__name__)

todos = [
    {"label": "Sample Todo 1", "done": False, "id":1},
    {"label": "Sample Todo 2", "done": False, "id":2}
]

@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos), 200


@app.route("/todos", methods=["POST"])
def add_todo():
    new_todo = request.get_json()

    if not new_todo or "label" not in new_todo or "done" not in new_todo:
        return jsonify({"msg": "Invalid body"}), 400

    todos.append(new_todo)
    return jsonify(todos), 200


@app.route("/todos/<int:position>", methods=["DELETE"])
def delete_todo(position):
    if position < 0 or position >= len(todos):
        return jsonify({"msg": "Position out of range"}), 400
    
    todos.pop(position)
    return jsonify(todos), 200

if __name__ == "__main__":
    app.run(debug=True)
