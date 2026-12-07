# Generic MQTT client wrapper (communication layer only, no project logic)
# publish/subscribe pattern based on yuryyu/SmartHome agent.py (MIT), adapted to paho-mqtt 2.x
import json
import uuid
import paho.mqtt.client as mqtt
import config


class MqttAgent:
    def __init__(self, name, will_topic=None, will_data=None):
        self.name = name
        self.connected = False
        self.subscriptions = {}                            
        client_id = f"{name}-{uuid.uuid4().hex[:6]}"        
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2,
                                  client_id=client_id)
        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message
        self.client.on_disconnect = self._on_disconnect

    
        if will_topic:
            self.client.will_set(will_topic, json.dumps(will_data), qos=1, retain=True)

  
    def _on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            print(f"[{self.name}] connect failed: {reason_code}")
            return
        print(f"[{self.name}] connected")
        self.connected = True
        for topic in self.subscriptions:                   
            self.client.subscribe(topic)

    def _on_disconnect(self, client, userdata, disconnect_flags, reason_code, properties):
        self.connected = False
        print(f"[{self.name}] disconnected: {reason_code}")

    def _on_message(self, client, userdata, msg):
        try:
            data = json.loads(msg.payload)
        except json.JSONDecodeError:
            print(f"[{self.name}] bad JSON on {msg.topic}: {msg.payload!r}")
            return
        for sub, handler in self.subscriptions.items():
            if mqtt.topic_matches_sub(sub, msg.topic):       
                handler(msg.topic, data)

   
    def connect(self):
        self.client.connect(config.BROKER_HOST, config.BROKER_PORT, config.KEEPALIVE_S)
        self.client.loop_start()                            

    def disconnect(self):
        self.client.loop_stop()
        self.client.disconnect()

    def publish(self, topic, data, qos=0, retain=False):
        if not self.connected:
            print(f"[{self.name}] can't publish, not connected")
            return
        self.client.publish(topic, json.dumps(data), qos=qos, retain=retain)

    def subscribe(self, topic, handler):
        self.subscriptions[topic] = handler                 
        if self.connected:
            self.client.subscribe(topic)


if __name__ == "__main__":
    import time

    def show(topic, data):
        print("got", topic, data)

    a = MqttAgent("test",
                  will_topic=config.TOPIC_ROOT + "/test/status",
                  will_data={"online": False})
    a.subscribe(config.TOPIC_ROOT + "/test", show)   # before connect, on purpose
    a.connect()
    time.sleep(3)
    a.publish(config.TOPIC_ROOT + "/test", {"hello": 1})
    time.sleep(2)
    a.disconnect()