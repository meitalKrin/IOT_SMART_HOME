

# Broker 
BROKER_HOST = "broker.hivemq.com"
BROKER_PORT = 1883
KEEPALIVE_S = 60

#DB
DB_FILE = "parking.db"
# Topics 
TOPIC_ROOT = "mei_parking/lot"

TOPIC_CAR_EVENT   = f"{TOPIC_ROOT}/car/event"
TOPIC_PARKING_COUNT = f"{TOPIC_ROOT}/parking/count"
TOPIC_GATE_STATE    = f"{TOPIC_ROOT}/gate/state"
GATE_AUTO_CLOSE_S   = 3
TOPIC_CO_READING  = f"{TOPIC_ROOT}/co/reading"
TOPIC_GATE_CMD    = f"{TOPIC_ROOT}/gate/cmd"
TOPIC_GATE_STATE  = f"{TOPIC_ROOT}/gate/state"
TOPIC_BUTTON      = f"{TOPIC_ROOT}/gate/btn"
TOPIC_ALL         = f"{TOPIC_ROOT}/#"    # for the data manager

# Payload values 
CAR_ARRIVAL   = "arrival"
CAR_DEPARTURE = "departure"
GATE_OPEN     = "open"
GATE_CLOSE    = "close"

# Lot
CAPACITY = 10

#  Air quality (ppm)  # source: https://www.co2meter.com/blogs/news/carbon-monoxide-levels-chart
CO_WARN_PPM  = 35 
CO_ALARM_PPM = 100  # OSHA: remove workers from exposure above 100 ppm

CO_SPIKE_MIN = 101          # spike value range (above the alarm level)
CO_SPIKE_MAX = 120
CO_SPIKE_EVERY_MIN = 8      # ticks between spikes (random in this range)
CO_SPIKE_EVERY_MAX = 20
#  Emulator timing (seconds)
CO_PUBLISH_INTERVAL_S = 2
CAR_EVENT_MIN_S = 1
CAR_EVENT_MAX_S = 5
C0_UP_CHANCE = 60 # control the chance of CO going up or down defult 60%
CAR_UP_CHANCE = 30 # control the chance of CAR going up or down defult 40%
PARKING_TICK_MIN_MS = 2000   # shortest gap between cars
PARKING_TICK_MAX_MS = 6000   # longest gap between cars