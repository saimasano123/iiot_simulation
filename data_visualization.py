import paho.mqtt.client as mqtt
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import json
import threading

data = []
new_data = False

def on_message(client, userdata, message):
    global new_data
    payload = message.payload.decode("utf-8")
    json_data = json.loads(payload)
    data.append((datetime.now(), json_data["temperature"], json_data["humidity"]))
    if len(data) > 100:
        data.pop(0)
    new_data = True

def start_mqtt():
    client = mqtt.Client()
    client.connect("localhost", 1883)
    client.subscribe("sensor/data")
    client.on_message = on_message
    client.loop_forever()

mqtt_thread = threading.Thread(target=start_mqtt)
mqtt_thread.daemon = True
mqtt_thread.start()

plt.ion()
fig, ax = plt.subplots()

print("Visualization started! Waiting for data...")

while True:
    if new_data and len(data) > 1:
        df = pd.DataFrame(data, columns=["timestamp", "temperature", "humidity"])
        ax.clear()
        ax.plot(df["timestamp"], df["temperature"], label="Temperature", color="red")
        ax.plot(df["timestamp"], df["humidity"], label="Humidity", color="blue")
        ax.legend()
        ax.set_xlabel("Time")
        ax.set_ylabel("Value")
        ax.set_title("Real-Time Sensor Data")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.pause(0.1)
        new_data = False
    else:
        plt.pause(0.1)
