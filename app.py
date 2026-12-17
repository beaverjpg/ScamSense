from flask import Flask, render_template, request
from detector import analyze_message
from history import save_scan, get_history

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    message = ""

    if request.method == "POST":

        message = request.form.get("message", "").strip()

        if message:
            result = analyze_message(message)
            save_scan(message, result)

    return render_template(
        "index.html",
        result=result,
        message=message
    )


@app.route("/history")
def history():

    scans = get_history()

    return render_template(
        "history.html",
        scans=scans
    )


if __name__ == "__main__":
    app.run(debug=True)