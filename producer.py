from kafka import KafkaProducer
import requests, json, time

API_KEY = "c0524b8ca2f8526394fcf0934eb816e3"
CITY = "Bangalore"
URL = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

while True:
    try:
        r = requests.get(URL).json()
        print("API RESPONSE:", r)

        # Only proceed if API returned valid 'main'
        if "main" in r:
            data = {
                "timestamp": time.strftime('%Y-%m-%d %H:%M:%S'),
                "temperature": r['main']['temp'],
                "humidity": r['main']['humidity'],
                "wind_speed": r['wind']['speed'],
                "pressure": r['main']['pressure']
            }

            producer.send('weather-data', data)
            print("Sent:", data)

        else:
            print("Error: API did not return expected data. Skipping this cycle.")

    except Exception as e:
        print("Error occurred:", e)

    # Wait 5 minutes
    print("Waiting 5 minutes for next update...\n")
    time.sleep(300)   # 5 minutes

