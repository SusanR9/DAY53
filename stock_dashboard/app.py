from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

API_KEY = "JWLVE21URVIRK6M9"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/get_stock", methods=["POST"])
def get_stock():
    return jsonify({"message": "API working"})


print(app.url_map)

if __name__ == "__main__":
    app.run(debug=True)