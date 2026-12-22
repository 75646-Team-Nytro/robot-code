# mission_05.py  -- Reaching Roots
# Attachment: FRONT motor, CUSTOM gear ratio.

from pybricks.tools import multitask, run_task, wait
from field import LEAVE_RED_NORTH

START = (71,173.5,0)     # x, y (cm), facing north
END = (71, 173.5)


async def mission(robot):
    # robot is already at START, facing north
    # Raise the attachment to approach angle and move in
   
    await multitask(
        robot.straight(110),
        robot.front_attachment.run_to(27),
    )
    # Turn to position attachment
    await robot.turn(20)

    # flip the roots up and over
    await wait(500)
    motor = robot.front_attachment.motor
    normal = motor.control.limits()
    motor.control.limits(acceleration=20000)
    await motor.run_target(normal[0], 90 * robot.front_attachment.ratio)
    motor.control.limits(*normal)
    await wait(500)
    
    # back up to mission END
    robot.hub.display.char('@')
    await multitask(
        robot.front_attachment.run_to(0),
        robot.straight(-100),
    )
   
    await robot.hub.speaker.beep(500, 300)
    #########################
    # END of Tyler's code
    #########################
    # robot is now at END


# Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    from navigation import check_location
    robot = Robot()
    robot.front_attachment.home()
    robot.start_at(START)
    run_task(mission(robot))
    robot.front_attachment.run_to(0)
    check_location(robot, END, "Mission 5 END")   # did we end where END says?
