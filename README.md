# IIoT Sensor Network Simulation
## ITAI 3377 - Lab 04
### Student: Saima Sano

## Project Overview
This project simulates an Industrial Internet of Things (IIoT) 
sensor network using three protocols: MQTT, CoAP, and OPC UA. 
The simulation generates real-time temperature and humidity data 
and visualizes it using matplotlib.

## Project Structure
```
iiot_simulation/
├── README.md
├── mqtt_sensor_simulation.py
├── coap_sensor_simulation.py
├── opcua_sensor_simulation.py
├── data_visualization.py
└── visualizations/
    ├── mqtt_visualization.png
    ├── opcua_visualization.png
    └── visualization_demo.png
```

## Requirements
- Python 3.11.9
- pandas
- numpy
- paho-mqtt
- aiocoap
- asyncua
- matplotlib
- Mosquitto MQTT Broker

## Setup Instructions

### 1. Clone the repository
```
git clone https://github.com/saimasano123/iiot_simulation
```

### 2. Create and activate virtual environment
```
python -m venv venv
venv\Scripts\activate
```

### 3. Install required packages
```
pip install pandas numpy paho-mqtt aiocoap asyncua matplotlib
```

### 4. Install Mosquitto MQTT Broker
Download from: https://mosquitto.org/download/

## Running the Simulation

### Step 1 - Mosquitto runs automatically as Windows service

### Step 2 - Run MQTT Sensor
```
python mqtt_sensor_simulation.py
```

### Step 3 - Run OPC UA Sensor
```
python opcua_sensor_simulation.py
```

### Step 4 - Run Visualization
```
python data_visualization.py
```

## Protocols Used

### MQTT
- Lightweight publish/subscribe protocol
- Used for real-time sensor data transmission
- Runs on port 1883

### CoAP
- Constrained Application Protocol
- Designed for low-power IoT devices
- REST-based communication

### OPC UA
- Industrial standard protocol
- Secure and reliable data exchange
- Runs on port 4840

## Results
Real-time visualization shows temperature (red line) 
and humidity (blue line) updating every second.