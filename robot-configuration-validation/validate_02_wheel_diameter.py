# File Name: validation_wheel_diameter
from robot_setup_nytro import *

def wheel_diameter_test():
    drive_base.straight(1000, then=Stop.BRAKE)
    wait(500)
    wheel_degrees = (abs(left_wheel.angle()) + abs(right_wheel.angle())) / 2
    expected = 1000 / (pi * WHEEL_DIAMETER) * 360
    print("WHEEL_DIAMETER:", WHEEL_DIAMETER)
    print("Wheel degrees:", wheel_degrees, " expected:", expected)
    print("Now measure the real distance and compute:")
    print("  new diameter = ", WHEEL_DIAMETER, " x measured_mm / 1000")

drive_base.settings(straight_speed=150, straight_acceleration=200)
drive_base.use_gyro(True)        # keeps it straight; distance still comes from the wheels
wait_for_gyro()
left_wheel.reset_angle(0)
right_wheel.reset_angle(0)

wheel_diameter_test()
raise SystemExit