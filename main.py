#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (Motor, TouchSensor, ColorSensor,
                                 InfraredSensor, UltrasonicSensor, GyroSensor)
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch, DataLog
from pybricks.robotics import DriveBase
from pybricks.media.ev3dev import SoundFile, ImageFile

from pyhuskylens import *

# This program requires LEGO EV3 MicroPython v2.0 or higher.
# Click "Open user guide" on the EV3 extension tab for more information.


# Create your objects here.
ev3 = EV3Brick()
hl = HuskyLens(Port.S4)

back_motor = Motor(Port.B)
front_motor = Motor(Port.A)

camera_center = 160
K = 1.2


def drive(turn):
    # 1. If both sides of the camera feed have a wall, then robot goes straight
    
    # 300 degrees makes the robot run continuously
    front_motor.run(-300 + turn)
    back_motor.run(300 - turn)

def stop_motors():
    front_motor.stop()
    back_motor.stop()

def setup():
    ev3.speaker.beep()
    wait(500)


def main():
    setup()

    # A condition that continuously checks so that we are stuck in an infinite loop
    while True:
        print("Loopy loops lopa")
        # This function gets the data of a block
        # Each block has a coordinate
        blocks = hl.get_blocks()
        print(blocks)
        # "P-control"
        # P-control is a way to compute how strongly to correct based on how far the robot is far the target
        # x positoon -> computes error -> outputs motion correction

        if blocks:
            # Detect if there are objects on the right or left
            left = None
            right = None
            for b in blocks:
                if b.x < 100:
                    left = b.x
                elif b.x > 220:
                    right = b.x

            # the target variable represents the desired center position the robot should move towards
            target = camera_center
            if left is not None and right is not None:
                target = (left + right)/2
            elif left is not None:
                target = left + 80
            elif right is not None:
                target = right - 80
            else: 
                target = camera_center

            
            # Calculates how far is the target from the center of the camera and tries to correct it as the center           
            error = camera_center - target
            # Turning this into motion output
            # K is the variable for how fast you want the robot to be
            turn = error * K

            drive(turn)
            wait(50)
        elif not blocks:
            stop_motors()


if __name__ == "__main__":
    main()