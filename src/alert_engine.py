class AlertEngine:
    def __init__(self, temp_limit=35, humidity_limit=80):
        self.temp_limit = temp_limit
        self.humidity_limit = humidity_limit

    def evaluate(self, weather_data):
        alerts = []
        temp = weather_data['main']['temp']
        humidity = weather_data['main']['humidity']
        condition = weather_data['weather'][0]['main']

        if temp > self.temp_limit:
            alerts.append(f"🔥 HEAT ALERT: Temperature is {temp}°C")
        
        if humidity > self.humidity_limit:
            alerts.append(f"💧 HUMIDITY ALERT: Humidity at {humidity}%")
            
        if condition in ["Rain", "Thunderstorm", "Drizzle"]:
            alerts.append(f"⛈️ WEATHER WARNING: {condition} detected")

        return alerts