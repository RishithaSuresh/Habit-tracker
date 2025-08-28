from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# In-memory habit list (resets on server restart)
habits = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        habit = request.form.get('habit')
        if habit:
            habits.append(habit)
        return redirect('/')
    return render_template('index.html', habits=habits)

if __name__ == '__main__':
    app.run(debug=True)
