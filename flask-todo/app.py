from flask import Flask, render_template, request,redirect
app = Flask(__name__)
tasks = []
@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)
@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    tasks.append({'task':task,'done':False})
    return redirect('/')
@app.route('/delete/<int:index>')
def delete(index):
    if index < len(tasks):
        tasks.pop(index)
    return redirect('/')
@app.route('/done/<int:index>')
def done(index):
    if index < len(tasks):
        tasks[index]['done'] = True
    return redirect('/')
if __name__ == '__main__':
    app.run(debug=True)
    