import paho.mqtt.client as mqtt
import random
import time

broker = "localhost"
port = 1883
topic = "sensor/data"

def simulate_sensor_data():
    while True:
        temperature = random.uniform(20.0, 25.0)
        humidity = random.uniform(30.0, 50.0)
        payload = f'{{"temperature": {temperature}, "humidity": {humidity}}}'
        client.publish(topic, payload)
        print(f"Published: {payload}")
        time.sleep(1)

try:
    client = mqtt.Client()
    client.connect(broker, port)
    print("Connected to MQTT broker successfully!")
    simulate_sensor_data()
except Exception as e:
    print(f"Error: {e}")
    input("Press Enter to exit...")