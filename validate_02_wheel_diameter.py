# File Name: validation_wheel_diameter.py
# Drive exactly 1000 mm, then measure how far the robot really went.
# Put the robot on a long straight stretch with room for 1 meter.

from pybricks.tools import run_task, wait
from pybricks.parameters import Stop
from umath import pi
from nytro_robot import Robot, WHEEL_DIAMETER

robot = Robot()
robot.settings(straight_speed=250, straight_acceleration=500)   # slow, no slipping
robot.wait_until_still()          # gyro is already on in Robot()
robot.left_wheel.reset_angle(0)
robot.right_wheel.reset_angle(0)


async def wheel_diameter_test():
    await robot.straight(1000, then=Stop.BRAKE)
    await wait(500)
    wheel_degrees = (abs(robot.left_wheel.angle()) + abs(robot.right_wheel.angle())) / 2
    expected = 1000 / (pi * WHEEL_DIAMETER) * 360
    print("WHEEL_DIAMETER:", WHEEL_DIAMETER)
    print("Wheel degrees:", wheel_degrees, " expected:", expected)
    print("Now measure the real distance and compute:")
    print("  new diameter =", WHEEL_DIAMETER, "x measured_mm / 1000")


run_task(wheel_diameter_test())