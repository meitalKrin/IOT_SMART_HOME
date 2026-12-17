
import time
from datetime import datetime

import config
import db
from mqtt_agent import MqttAgent

#Maps incoming sensor/device to MQTT topic
SOURCES = {
    config.TOPIC_CO_READING:    ("co",      "co_ppm"),
    config.TOPIC_PARKING_COUNT: ("parking", "empty_spaces"),
    config.TOPIC_GATE_STATE:    ("gate",    "state"),
}

#alerts only fire on state transitions no SPAM
last_state = {"co": "NORMAL", "parking": "SPACE"}
agent = MqttAgent("manager")# create a mqtt obj



def co_state(ppm):
    if ppm > config.CO_ALARM_PPM:
        return "ALARM"
    if ppm > config.CO_WARN_PPM:
        return "WARNING"
    return "NORMAL"


def parking_state(empty):
    return "FULL" if empty == 0 else "SPACE"



def send_alert(level, device, message):
    db.add_alert(level, device, message)
    agent.publish(config.TOPIC_ALERTS,
                  {"level": level, "device": device, "message": message,
                   "time": datetime.now().isoformat(sep=" ", timespec="seconds")},
                  qos=1)
    print(f"[{level}] {device}: {message}")

# call co_state and log if returns NOT NORMAL
def check_co(ppm):
    state = co_state(ppm)
    if state == last_state["co"]:
        return                             
    last_state["co"] = state
    if state == "ALARM":
        send_alert("ALARM", "co", f"CO critical: {ppm} ppm")
    elif state == "WARNING":
        send_alert("WARNING", "co", f"CO high: {ppm} ppm")
    else:
        send_alert("INFO", "co", f"CO back to normal: {ppm} ppm")


def check_parking(empty):
    state = parking_state(empty)
    if state == last_state["parking"]:
        return
    last_state["parking"] = state
    if state == "FULL":
        send_alert("INFO", "parking", "Parking lot is full")
    else:
        send_alert("INFO", "parking", f"Parking has space again: {empty} free")


#message handler
def on_message(topic, data):
    if topic not in SOURCES:               
        return
    device, key = SOURCES[topic]
    value = data.get(key)
    if value is None:
        print(f"[manager] missing '{key}' in {topic}: {data}")
        return

    db.add_reading(device, value)
    #check role for devices with roles
    if device == "co":
        check_co(value)
    elif device == "parking":
        check_parking(value)


def main():
    db.init_db()
    agent.subscribe(config.TOPIC_ALL, on_message)
    agent.connect()
    print("[manager] running")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    agent.disconnect()


if __name__ == "__main__":
    main()