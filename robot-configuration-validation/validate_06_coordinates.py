# File Name: validate_coordinant_movement
from robot_setup_nytro import *


def turn_by_coordinante():
    drive_base.straight(50)
    drive_base.move_by(dx=510+7-24-50, dy=235+30-15)
    drive_base.turn(-90, absolute=True)
    #drive_base.straight(31-8)
    wait(3000)

drive_base.settings(straight_speed=100, straight_acceleration=200, turn_rate=90)
drive_base.use_gyro(True)        # keeps it straight; distance still comes from the wheels
wait_for_gyro()
left_wheel.reset_angle(0)
right_wheel.reset_angle(0)
print("Robot ready for programming")

turn_by_coordinante()
raise SystemExit
