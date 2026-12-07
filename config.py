

# Broker 
BROKER_HOST = "broker.hivemq.com"
BROKER_PORT = 1883
KEEPALIVE_S = 60

# Topics 
TOPIC_ROOT = "mei_parking/lot"

TOPIC_CAR_EVENT   = f"{TOPIC_ROOT}/car/event"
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

#  Emulator timing (seconds)
CO_PUBLISH_INTERVAL_S = 2
CAR_EVENT_MIN_S = 1
CAR_EVENT_MAX_S = 5