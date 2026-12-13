# CO sensor
import random

from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QLabel
import config
from emulator_base import EmulatorWindow, run


class CoSensor(EmulatorWindow):
    def __init__(self):
        super().__init__("co", "Emulator: CO Sensor")
        self.co = 34
        self.ticks_since_spike = 0
        self.next_spike_in = random.randint(config.CO_SPIKE_EVERY_MIN, config.CO_SPIKE_EVERY_MAX)
        self.value_label = QLabel(str(self.co))
        self.form.addRow("CO (ppm):", self.value_label)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(1000)         

    def tick(self):
        # move up or down by 1
        if random.randint(1, 100) <= config.C0_UP_CHANCE:
            self.co += 1
          
        else:
            self.co -= 1
            
        self.co = max(0, self.co)

        #random spike to 100
        self.ticks_since_spike += 1
        if self.ticks_since_spike >= self.next_spike_in:
            shown = random.randint(config.CO_SPIKE_MIN, config.CO_SPIKE_MAX)
            self.ticks_since_spike = 0
            self.next_spike_in = random.randint(config.CO_SPIKE_EVERY_MIN, config.CO_SPIKE_EVERY_MAX)
        else:
            shown = self.co

        # show the number
        self.value_label.setText(str(shown)) 

        # colour
        if shown > config.CO_ALARM_PPM:
            color = "red"
        elif shown > config.CO_WARN_PPM:
            color = "yellow"
        else:
            color = "green"
        self.warningColor.setStyleSheet(f"background-color: {color};")
        self.publish(config.TOPIC_CO_READING, {"co_ppm": shown})

if __name__ == "__main__":
    run(CoSensor)