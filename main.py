
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def calculate():

    bmi = None
    error = None

    if request.method == "POST":

        if 'Weight' in request.form and 'Height' in request.form:

            weight = float(request.form.get('Weight'))
            height = float(request.form.get('Height'))

            if weight > 0 and height > 0:

                bmi = round(weight / ((height / 100) ** 2), 2)

            else:
                error = "Please enter valid values."

    return render_template("index.html", bmi=bmi, error=error)


if __name__ == "__main__":
    app.run(debug=True)
