from flask import Flask, render_template, request

app = Flask(__name__)
workouts = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        exercise = request.form['exercise']
        sets = request.form['sets']
        reps = request.form['reps']
        weight = request.form['weight']
        workouts.append({
            'exercise': exercise,
            'sets': sets,
            'reps': reps,
            'weight': weight
        })
    return render_template('index.html', workouts=workouts)

if __name__ == '__main__':
    app.run(debug=True)


        