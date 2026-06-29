from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# OpenWeatherMap ki free API key yahan dalein
API_KEY = "YOUR_API_KEY" 

@app.route('/api/weather', methods=['GET'])
def get_weather():
    # User se query parameter mein city ka naam lena (e.g., /api/weather?city=Lahore)
    city = request.args.get('city')
    
    if not city:
        return jsonify({"error": "City name is required"}), 400

    # OpenWeatherMap ka URL jahan se data fetch karna ha
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()

        # Agar sheher nahi mila ya koi aur error aya
        if response.status_code != 200:
            return jsonify({"error": data.get("message", "City not found")}), response.status_code

        # Data ko clean karke apna customized API response banana
        weather_profile = {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": f"{round(data['main']['temp'])}°C",
            "description": data["weather"][0]["description"].title(),
            "humidity": f"{data['main']['humidity']}%",
            "wind_speed": f"{data['wind']['speed']} km/h"
        }

        return jsonify(weather_profile), 200

    except Exception as e:
        return jsonify({"error": "Something went wrong", "details": str(e)}), 500

if __name__ == '__main__':
    # Server ko run karna local machine par
    app.run(debug=True, port=5000)