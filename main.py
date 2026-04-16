from flask import Flask
import numpy as np

app = Flask(__name__)

@app.route("/")

def home():
    return "this is the home page to record your face"

if __name__ == "__main__":
    app.run(debug = 1)
