from flask import Flask, render_template, request, url_for, redirect

app = Flask(__name__, template_folder='templates')


messages = []

@app.route('/', methods=["GET", "POST"])
def home():
    
    if request.method == "POST":
        msg = request.form["message"]
        messages.append(msg)
        
        # print(msg)
        return redirect(url_for("home"))

    return render_template('index.html', messages=messages)

@app.route("/<int:index>")
def delete(index):
    if 0 <= index < len(messages):
        messages.pop(index)
    return redirect(url_for("home"))


@app.route('/about.html')
def about():
    return render_template('about.html')
    
if __name__ == '__main__':
    app.run(debug=True)