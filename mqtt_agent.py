# Generic MQTT client wrapper (communication layer only, no project logic)
# publish/subscribe pattern based on yuryyu/SmartHome agent.py (MIT), adapted to paho-mqtt V2
import json
import uuid
import paho.mqtt.client as mqtt
import config


class MqttAgent:
    def __init__(self, name, will_topic=None, will_data=None): #make a will if a client dies unexpectedly
        self.name = name
        self.connected = False #Tracks active successful broker connection
        self.subscriptions = {}                            
        client_id = f"{name}-{uuid.uuid4().hex[:6]}"   #Unique client IDs     
        #mqtt obj and init
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2,
                                  client_id=client_id)
        #pahos thread calls these when events happen
        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message
        self.client.on_disconnect = self._on_disconnect

        #Last Will
        if will_topic:
            self.client.will_set(will_topic, json.dumps(will_data), qos=1, retain=True)

#---MQTT Callbacks:
    def _on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            print(f"[{self.name}] connect failed: {reason_code}")
            return
        print(f"[{self.name}] connected") ##successful broker connection
        self.connected = True
        for topic in self.subscriptions:   #resubscribe to everything after every connect             
            self.client.subscribe(topic)
   
    def _on_disconnect(self, client, userdata, disconnect_flags, reason_code, properties):
        self.connected = False
        print(f"[{self.name}] disconnected: {reason_code}")#logs the reason code when disconnected.

    def _on_message(self, client, userdata, msg):#subscribed message arrives
        try:
            data = json.loads(msg.payload)
        except json.JSONDecodeError:
            print(f"[{self.name}] bad JSON on {msg.topic}: {msg.payload!r}")
            return
        for sub, handler in self.subscriptions.items(): # route the message to every handler whose subscription matches (wildcards included)
            if mqtt.topic_matches_sub(sub, msg.topic):       
                handler(msg.topic, data)

   #go online
    def connect(self):
        self.client.connect(config.BROKER_HOST, config.BROKER_PORT, config.KEEPALIVE_S)
        self.client.loop_start()                            
    #go offline cleanly
    def disconnect(self):
        self.client.loop_stop()
        self.client.disconnect()
    #send a message
    def publish(self, topic, data, qos=0, retain=False):
        if not self.connected:
            print(f"[{self.name}] can't publish, not connected")
            return
        self.client.publish(topic, json.dumps(data), qos=qos, retain=retain)
    #ask to receive a topic
    def subscribe(self, topic, handler):
        self.subscriptions[topic] = handler                 
        if self.connected:
            self.client.subscribe(topic)



