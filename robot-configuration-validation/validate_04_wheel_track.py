# File Name: wheel_track_validation
from robot_setup_nytro import *

def wheel_track_test():
    drive_base.turn(3600)               # 10 full spins
    wait(500)
    wheel_degrees = (abs(left_wheel.angle()) + abs(right_wheel.angle())) / 2
    robot_degrees = abs(prime_hub.imu.heading())
    track = WHEEL_DIAMETER * wheel_degrees / robot_degrees

    print("WHEEL_TRACK:", WHEEL_TRACK)
    print("WHEEL_DIAMETER:", WHEEL_DIAMETER)
    print('Wheel degrees:', wheel_degrees)
    print('Robot degrees:', robot_degrees)
    print('Measured wheel track:', track)
    print("Wheel Track > 141 and < 142.5 is acceptable.")

drive_base.settings(straight_speed=100, straight_acceleration=200)
drive_base.use_gyro(True)        # keeps it straight; distance still comes from the wheels
wait_for_gyro()
left_wheel.reset_angle(0)
right_wheel.reset_angle(0)


wheel_track_test()
raise SystemExit