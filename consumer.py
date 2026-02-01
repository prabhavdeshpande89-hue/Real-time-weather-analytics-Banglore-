from kafka import KafkaConsumer
import psycopg2, json

conn = psycopg2.connect("dbname=weatherdb user=postgres password=admin123 host=localhost")
cursor = conn.cursor()

consumer = KafkaConsumer(
    'weather-data',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda v: json.loads(v.decode('utf-8'))
)

for msg in consumer:
    d = msg.value
    cursor.execute("""
        INSERT INTO weather (timestamp, temperature, humidity, wind_speed, pressure)
        VALUES (%s, %s, %s, %s, %s)
    """, (d['timestamp'], d['temperature'], d['humidity'], d['wind_speed'], d['pressure']))
    conn.commit()
    print("Inserted:", d)
