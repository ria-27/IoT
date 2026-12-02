# =====================================================
# IoT BASED HOME SECURITY SYSTEM
# Cisco Packet Tracer Mini Project
# =====================================================
# FEATURES:
# 1. Motion sensor detects intruders or unauthorized movement.
# 2. Rocker switch is used to arm/disarm the security system.
# 3. Security light turns ON when motion is detected.
# 4. Alarm activates when an intrusion is detected.
# 5. Smartphone notification is simulated through alert messages.
# 6. System continuously monitors the surroundings in real time.
# 7. Light and alarm automatically turn OFF when no motion is detected.
# 8. Provides basic home security using IoT devices and MCU programming.

# COMPONENTS USED:
# - MCU-PT
# - Motion Sensor
# - Rocker Switch
# - Light
# - Alarm
# - Smartphone

# WORKING:
# - Turn ON the rocker switch to arm the security system.
# - Motion sensor monitors the environment.
# - If motion is detected:
#       -> Light turns ON
#       -> Alarm turns ON
#       -> Smartphone alert is generated
# - If no motion is detected:
#       -> Light turns OFF
#       -> Alarm turns OFF
# - If rocker switch is OFF:
#       -> Security system remains disabled

from gpio import *
from time import *

pinMode(0,IN)   # Motion Sensor
pinMode(1,IN)   # Rocker Switch
pinMode(2,OUT)  # Light
pinMode(3,OUT)  # Alarm

while True:
    security = digitalRead(1)

    if security > 0:     # Rocker Switch ON

        motion = digitalRead(0)

        if motion > 0:

            print("INTRUDER DETECTED")
            print("Alert sent to Smartphone")

            customWrite(2,"2")   # Light ON
            digitalWrite(3,HIGH)   # Alarm ON

        else:

            customWrite(2,"0")
            digitalWrite(3,LOW)

    else:

        print("System Disarmed")

        customWrite(2,"0")
        digitalWrite(3,LOW)

    delay(1000)
