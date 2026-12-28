from pybricks.tools import run_task, wait
from nytro_robot import Robot

robot = Robot()
print("Robot ready for programming")

async def validate_left_wheel():
    robot.left_wheel.reset_angle(0)
    robot.right_wheel.reset_angle(0)

    robot.left_wheel.run(360)                 # starts the motor at 360cm/s; no await needed
    print("Manually observe if the left wheel is the wheel that moves.")
    print("The left motor should be in port A and default turning counterclockwise")
    await wait(5000)                         # await: actually pause 5 seconds
    robot.left_wheel.stop()
    print("Left wheel turned", robot.left_wheel.angle(), "degrees")

run_task(validate_left_wheel())