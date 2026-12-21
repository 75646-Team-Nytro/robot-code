# File Name: validation_wheel_track.py
# This program will spin the robot 10 full turns in place. The gyro measures how far the
# robot really turned; the wheels measure how far they rolled. Together
# they give the real wheel track (distance between the wheel centers).
# Put the robot on an open spot of the mat with room to spin.

from pybricks.tools import run_task, wait
from nytro_robot import Robot, WHEEL_DIAMETER, WHEEL_TRACK

robot = Robot()
robot.start_at((0, 0, 0))         # waits until still, resets the gyro to 0
robot.left_wheel.reset_angle(0)
robot.right_wheel.reset_angle(0)


async def wheel_track_test():
    await robot.turn(3600)                # 10 full spins (gyro-controlled)
    await wait(500)
    wheel_degrees = (abs(robot.left_wheel.angle()) + abs(robot.right_wheel.angle())) / 2
    robot_degrees = abs(robot.heading())
    track = WHEEL_DIAMETER * wheel_degrees / robot_degrees

    print("WHEEL_TRACK:", WHEEL_TRACK)
    print("WHEEL_DIAMETER:", WHEEL_DIAMETER)
    print("Wheel degrees:", wheel_degrees)
    print("Robot degrees:", robot_degrees)
    print("Measured wheel track:", track)
    print("Difference from WHEEL_TRACK:", round(track - WHEEL_TRACK, 2), "mm (within 1 mm is good)")
    
run_task(wheel_track_test())