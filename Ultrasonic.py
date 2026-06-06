# Ultrasonic.py
import random

def get_distance():
    # Simulated sensor value (10 to 50 cm)
    return random.randint(10, 50)

# --- test run ---
if __name__ == "__main__":
    for i in range(5):
        print("Distance =", get_distance(), "cm")
