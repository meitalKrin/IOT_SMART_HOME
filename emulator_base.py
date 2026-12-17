
import sys
from datetime import datetime
from PyQt5.QtCore import QObject, QTimer, pyqtSignal
from PyQt5.QtWidgets import (QApplication, QFormLayout, QLabel, QPlainTextEdit,
                             QPushButton, QVBoxLayout, QWidget)

import config
from mqtt_agent import MqttAgent

# internal use only
class _Bridge(QObject):
    message = pyqtSignal(str, dict)

class EmulatorWindow(QWidget):
    def __init__(self, device, title):
        super().__init__()

        # design
        self.setWindowTitle(title)
        self.setFixedSize(400,200)
        #indecators
        self.warningColor = QLabel()
        self.warningColor.setFixedSize(24,24)
        self.warningColor.setStyleSheet("background-color: green;")

       
        #add to layout
        layout = QVBoxLayout(self) 
        layout.addWidget(self.warningColor)
        self.form = QFormLayout()
        layout.addLayout(self.form)

    # MQTT
        self.handlers = {}                          # topic to function to call
        self.bridge = _Bridge()
        self.bridge.message.connect(self.dispatch)  # dispatch runs on the GUI thread
        self.agent = MqttAgent(device)
        self.agent.connect()

    # MQTT send
    def publish(self, topic, data, retain=False):
        self.agent.publish(topic, data, retain=retain)

    # MQTT: receive
    def subscribe(self, topic, handler):
        self.handlers[topic] = handler
        # paho's thread only emits the signal; it never touches widgets
        self.agent.subscribe(topic, self.bridge.message.emit)

    def dispatch(self, topic, data):
        # now we are on the GUI thread, safe to update labels
        if topic in self.handlers:
            self.handlers[topic](topic, data)

    # MQTT: clean exit when the window closes
    def closeEvent(self, event):
        self.agent.disconnect()
        event.accept()
       
def run(window_class):
    # create the window
    app = QApplication(sys.argv)  
    w = window_class()            
    w.show()                      
    sys.exit(app.exec_())         
