# Emulator 3: gate relay - opens when the parking count changes, closes by itself
from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QLabel
import config
from emulator_base import EmulatorWindow, run


class GateRelay(EmulatorWindow):
    def __init__(self):
        super().__init__("gate", "Emulator: Gate Relay")
        self.lastCount = None
        self.state_label = QLabel("CLOSED")
        self.form.addRow("Gate:", self.state_label)
        self.warningColor.setStyleSheet("background-color: red;")

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.close_gate)

        self.subscribe(config.TOPIC_PARKING_COUNT, self.on_count)

    def on_count(self, topic, data):
        count = data["empty_spaces"]

        # first message: only remember it
        if self.lastCount is None:
            self.lastCount = count
            return

        # count changed -> a car came in or left -> open
        if count != self.lastCount:
            self.lastCount = count
            self.open_gate()

    def open_gate(self):
        self.state_label.setText("OPEN")
        self.warningColor.setStyleSheet("background-color: green;")
        self.publish(config.TOPIC_GATE_STATE, {"state": "OPEN"}, retain=True)
        self.timer.start(config.GATE_AUTO_CLOSE_S * 1000)

    def close_gate(self):
        self.timer.stop()
        self.state_label.setText("CLOSED")
        self.warningColor.setStyleSheet("background-color: red;")
        self.publish(config.TOPIC_GATE_STATE, {"state": "CLOSED"}, retain=True)


if __name__ == "__main__":
    run(GateRelay)