# File Name: validation_gyro_calibration.py
# This program instructs the programmer to manually spin the robot
# 5 times clockwise, 5 times counterclockwise.
# This adjusts the default settings for accurate gyro turns.
# This program needs to be run each time the firmware is updated.

from pybricks.parameters import Axis, Button, Color
from pybricks.tools import wait
from nytro_robot import Robot

robot = Robot()
hub = robot.hub        # the same PrimeHub the robot uses
ROTATIONS = 5          # full turns by hand in each direction


def wait_until_still():
    hub.light.on(Color.RED)            # red = wait, don't touch
    while not hub.imu.ready() or not hub.imu.stationary():
        wait(50)
    hub.light.on(Color.GREEN)          # green = ready


def wait_for_button(button):
    while button not in hub.buttons.pressed():
        wait(10)
    while button in hub.buttons.pressed():
        wait(10)


def measure(direction):
    print("Line the robot up against the edge, then press the RIGHT button.")
    print("Wait for the light to turn from red to blue.")
    print("Then, manually turn the robot", ROTATIONS, "full turns", direction)
    wait_for_button(Button.RIGHT)
    wait_until_still()
    start = hub.imu.rotation(-Axis.Z, calibrated=False)

    hub.light.on(Color.BLUE)           # blue = turn it now
    print("After turning the robot", ROTATIONS, "times,")
    print("line it back up exactly, then press the RIGHT button.")
    wait_for_button(Button.RIGHT)
    wait_until_still()
    end = hub.imu.rotation(-Axis.Z, calibrated=False)

    per_turn = abs(end - start) / ROTATIONS
    print(direction, "- degrees reported per full turn:", per_turn)
    return per_turn


def print_imu_settings(title):
    (av_threshold, acc_threshold, av_bias,
     av_scale, acc_correction, heading_corr) = hub.imu.settings()
    print(title)
    print("  Angular velocity threshold:", av_threshold, "deg/s")
    print("  Acceleration threshold:    ", acc_threshold, "mm/s^2")
    print("  Angular velocity bias (x, y, z):",
          [round(v, 3) for v in av_bias], "deg/s")
    print("  Angular velocity scale (x, y, z):", av_scale)
    print("  Acceleration correction (+x, -x, +y, -y, +z, -z):")
    print("    ", acc_correction)
    print("  Heading correction:", heading_corr, "deg per full turn")
    print(" ")


print_imu_settings("CURRENT IMU SETTINGS:")
print(" ")
print("STEP 1: Validate Clockwise")
cw = measure("CLOCKWISE")
print(" ")
print("STEP 2: Validate Counterclockwise")
ccw = measure("COUNTERCLOCKWISE")
correction = (cw + ccw) / 2
print(" ")
if 350 < correction < 370:
    hub.imu.settings(heading_correction=correction)
    print("RESULT: Saved new heading_correction =", correction)
    print_imu_settings("NEW IMU SETTINGS:")
    print('!!THIS PROGRAM MUST BE RUN AFTER EVERY FIRMWARE UPDATE!!')
else:
    print("That number looks wrong - NOT saved. Try again more carefully.")