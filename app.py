from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = []

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/add')
def add():
    return render_template("add.html")

@app.route('/save', methods=['POST'])
def save():
    name = request.form['name'] 
    students.append(name)
    return redirect('/view')

@app.route('/view')
def view():
    return render_template("view.html", students=students)

app.run(debug=True)