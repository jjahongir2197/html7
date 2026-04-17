from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def check():

    if request.method == "POST":

        n = int(request.form["num"])

        if n > 0:
            return "Musbat son"
        elif n < 0:
            return "Manfiy son"
        else:
            return "0"

    return render_template("index.html")

app.run(debug=True)
