# File Name: validate_standard_movement
from robot_setup_nytro import *


left_wheel.reset_angle(0)
right_wheel.reset_angle(0)
print("Robot ready for programming")

left_wheel.run(90)
print("Manually observe if the left wheel is the wheel that moves.")
print("The left motor should be in port A and defalut turning counter clockwise")
wait(5000)
raise SystemExit
