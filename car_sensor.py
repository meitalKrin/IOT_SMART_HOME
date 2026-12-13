# Emulator 2: parking / car sensor - event publisher (random intervals)
from PyQt5.QtCore import QTimer
import random
from PyQt5.QtWidgets import QLabel
import config
from emulator_base import EmulatorWindow, run


class ParkingSensor(EmulatorWindow):
    def __init__(self):
        super().__init__("parking", "Emulator: Parking Sensor")
        self.emptySpace = config.CAPACITY
        self.event_label = QLabel(str(self.emptySpace))
        self.form.addRow("Last event:", self.event_label)
        

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(1000)   
        

    def tick(self):
        # move up or down by 1
        if random.randint(1, 100) <= config.CAR_UP_CHANCE:
            self.emptySpace += 1
                 
        else:
            self.emptySpace -= 1

        self.timer.start(random.randint(config.PARKING_TICK_MIN_MS, config.PARKING_TICK_MAX_MS))
        self.emptySpace = max(0, min(config.CAPACITY, self.emptySpace))
        self.event_label.setText(str(self.emptySpace)) 
     
        # colour
        if self.emptySpace == 0:
            color = "red"
        else:
            color = "green"
        self.warningColor.setStyleSheet(f"background-color: {color};")
                # send the count to the broker (the gate listens to this)
        self.publish(config.TOPIC_PARKING_COUNT, {"empty_spaces": self.emptySpace})


if __name__ == "__main__":
    run(ParkingSensor)