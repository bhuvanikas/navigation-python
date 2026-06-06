# Navigation.py
# Main logic for autonomous navigation robot (test version without hardware)

import time
import Motor          # your Motor.py file
import Ultrasonic     # your Ultrasonic.py file

print(" Autonomous Navigation Started...\n")

for i in range(15):   # run 15 steps
    distance = Ultrasonic.get_distance()
    print(f"Distance = {distance} cm")

    if distance > 20:
        Motor.move_forward()
    else:
        Motor.stop()
        Motor.turn_left()

    time.sleep(1)   # wait 1 second before next reading

print("\n Navigation Finished")
