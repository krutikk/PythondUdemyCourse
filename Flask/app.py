from flask import Flask
app = Flask(__name__)   

@app.route('/')
def hello_world():
    return 'Hello World! This is my first flask app'

@app.route('/index')
def index():
    return 'Hello World! from index page'

if __name__ == '__main__':
    app.run(debug=True)