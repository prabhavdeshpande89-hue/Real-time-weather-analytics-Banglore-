import psycopg2

conn = psycopg2.connect("dbname=weatherdb user=postgres password=YOUR_PASSWORD host=localhost")
cursor = conn.cursor()

cursor.execute("""
    SELECT temperature FROM weather ORDER BY timestamp DESC LIMIT 12
""")

rows = cursor.fetchall()
temps = [r[0] for r in rows]

if len(temps) > 0:
    prediction = sum(temps) / len(temps)
    print("Predicted Next-Hour Temperature:", prediction)
else:
    print("Not enough data yet.")
