from flask import Flask, render_template
import os


app = Flask(__name__)


@app.route("/")
def index():
    if os.listdir("templates"):
        files = os.listdir("templates")
        print(files)
        return render_template(str(files[0]))
    else:
        return "No file to run. Please upload a file using the Upload File app"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
