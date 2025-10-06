from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.errorhandler(404)
def page_not_found(error):
    return render_template("not_found.html"), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
