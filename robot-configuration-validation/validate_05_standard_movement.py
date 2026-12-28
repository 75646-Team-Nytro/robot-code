# File Name: validate_standard_movement
from robot_setup_nytro import *


def turn_by_turn():
    #drive_base.straight(424+118) meep
    drive_base.straight(510)
    drive_base.turn(-90, absolute=True)
    drive_base.straight(250)
    wait(3000)

drive_base.settings(straight_speed=100, straight_acceleration=200, turn_rate=90)
drive_base.use_gyro(True)        # keeps it straight; distance still comes from the wheels
wait_for_gyro()
left_wheel.reset_angle(0)
right_wheel.reset_angle(0)
print("Robot ready for programming")

turn_by_turn()
raise SystemExit
