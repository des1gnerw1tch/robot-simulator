"""Drives an SG90 servo to center (1.5 ms pulse at 50 Hz) and holds it for 10 seconds.
   Datasheet: https://www.friendlywire.com/projects/ne555-servo-safe/SG90-datasheet.pdf"""

import argparse
import time

from gpiozero import Servo

PIN = 13

def main():
    # gpiozero's defaults (1 ms min, 2 ms max, 20 ms frame) match the SG90 datasheet.
    servo = Servo(PIN)
    servo.mid()

    try:
        time.sleep(10)
    finally:
        servo.detach()
        servo.close()


if __name__ == "__main__":
    main()
