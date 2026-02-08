from flask import Flask, render_template, request
app = Flask(__name__)   

@app.route('/')
def hello_world():
    return 'Hello World! This is my first flask app'

@app.route('/index', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Handle form submission
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        
        return f'Thank you {name} for your message!'
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)