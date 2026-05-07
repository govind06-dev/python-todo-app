from flask import Flask, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def home():
    html = "<h1>Todo App</h1>"

    for i, task in enumerate(tasks):
        html += f"""
        {task}
        <a href='/delete/{i}'>Delete</a>
        <br>
        """

    html += """
    <form method='POST' action='/add'>
        <input name='task'>
        <input type='submit'>
    </form>
    """

    return html

@app.route('/add', methods=['POST'])
def add():
    task = request.form['task']
    tasks.append(task)
    return redirect('/')

@app.route('/delete/<int:index>')
def delete(index):
    tasks.pop(index)
    return redirect('/')

app.run(debug=True)