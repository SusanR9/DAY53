from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

# OPTION 1 (simple) → paste your real API key directly
API_KEY = "4c393d2b1b8396e826f5303ba8e50119"

# OPTION 2 (secure) → use environment variable
# API_KEY = os.environ.get("WEATHER_API_KEY")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_weather', methods=['POST'])
def get_weather():
    data = request.get_json()
    city = data.get("city")

    if not city:
        return jsonify({"error": "City name is required"}), 400

    # API request
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url).json()

    # Debug (optional)
    print(response)

    # Safe status check
    if str(response.get("cod")) != "200":
        return jsonify({"error": response.get("message", "City not found")}), 404

    weather_info = {
        "city": response["name"],
        "temperature": response["main"]["temp"],
        "description": response["weather"][0]["description"]
    }

    return jsonify(weather_info)

if __name__ == '__main__':
    app.run(debug=True)

    API_KEY = os.environ.get("WEATHER_API_KEY")