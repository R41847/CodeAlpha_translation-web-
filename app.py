from flask import Flask, render_template, request
from backend.preprocessing import preprocess_text
from backend.translator import translate_text
import webbrowser

app = Flask(__name__)

history = []

@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        text = request.form["text"]
        source = request.form["source"]
        target = request.form["target"]

        clean_text = preprocess_text(text)
        output = translate_text(clean_text, source, target)

        result = {
            "original": text,
            "clean": clean_text,
            "translated": output["translated"]
        }

        history.append(result)

    return render_template("index.html", result=result, history=history)


if __name__ == "__main__":
    webbrowser.open("http://127.0.0.1:5000/")
    app.run(debug=True)