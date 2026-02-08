
from flask import Flask, render_template,jsonify,request
app = Flask(__name__)   

items = [
    {
        "id": 1,
        "title": "Buy groceries",
        "description": "Milk, Bread, Eggs, Cheese",
        "done": False
        
    },
    {
        "id": 2,
        "title": "Learn Flask",
        "description": "Build a simple API with Flask",
        "done": False
        
    }
]   

@app.route('/')
def home():
    return "Welcome to my todo list API"

@app.route('/todos', methods=['GET'])
def todos():
    return jsonify(items)
 

@app.route('/todos/<int:id>', methods=['GET'])
def get_todo_by_id(id):
    todo = next((item for item in items if item['id'] == id), None)
    if todo:
        return jsonify(todo)
    return jsonify({'error': 'Todo not found'})

@app.route('/todos', methods=['POST'])
def create_todo():
    if not request.json or 'title' not in request.json:
        return jsonify({'error': 'Title is required'})
    new_todo = {
        'id': len(items) + 1,
        'title': request.json.get('title', 'Untitled'),
        'description': request.json.get('description', ''),
        'done': False
    }
    items.append(new_todo)
    return jsonify(new_todo)

@app.route('/todos/<int:id>', methods=['PUT'])
def update_todo(id):
    item = next((item for item in items if item['id'] == id), None)
    if not item:
        return jsonify({'error': 'Todo not found'})
    if not request.json:
        return jsonify({'error': 'Request body must be JSON'})
    item['title'] = request.json.get('title', item['title'])
    item['description'] = request.json.get('description', item['description'])
    item['done'] = request.json.get('done', item['done'])
    return jsonify(item)

@app.route('/todos/<int:id>', methods=['DELETE'])
def delete_todo(id):
    item = next((item for item in items if item['id'] == id), None)
    if not item:
        return jsonify({'error': 'Todo not found'})
    items.remove(item)
    return jsonify({'result': 'Todo deleted'}) 

if __name__ == '__main__':
    app.run(debug=True)