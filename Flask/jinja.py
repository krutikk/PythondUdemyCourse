from unicodedata import name
from flask import Flask, render_template, request, redirect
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

@app.route('/success/<name>')
def success(name):
    return render_template('success.html', name=name)


@app.route('/score/<result>')
def score(result):
    return render_template('score.html', result=result)

@app.route('/result')
def result():
    return render_template('result.html')

@app.route('/getResult', methods=['POST','GET'])
def getResult():
    total_score = 0
    if request.method == 'POST':
        maths = request.form['maths']
        science = request.form['science']
        english = request.form['english']
        total_score = float(maths) + float(science) + float(english)
        return f'Thank you for your message! Your scores are: Maths={maths}, Science={science}, English={english}, Total Score={total_score}'
    elif request.method == 'GET':
        return render_template('result.html')
    return redirect('/score/' + str(total_score))
    

if __name__ == '__main__':
    app.run(debug=True)