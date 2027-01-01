# mission_05.py  -- Reaching Roots
# Attachment: FRONT motor, CUSTOM gear ratio.

from pybricks.tools import multitask, run_task, wait
from field import LEAVE_RED_NORTH

START = (71,173,2)     # x, y (cm), facing north
END = (73.2, 172.5, 0)
ARM_SLACK = 8

async def mission(robot):
    # robot is already at START, facing north
    # Raise the attachment to approach angle and move in
    # Below is for testing
    # await self.motor.run_until_stalled(HOME_SPEED * self.ratio,
    #                                       Stop.COAST, HOME_POWER)
    #self.reset_angle(0)
    # Remove above when not testing
   
    await multitask(
        robot.straight(114),
        robot.front_attachment.run_to(30 + ARM_SLACK),
    )
    # Turn to position attachment
    await robot.turn(10)
    await robot.straight(-10)
    await wait(500)
    #await robot.straight(-18)

    # flip the roots up and over
    await wait(500)
    motor = robot.front_attachment.motor
    normal = motor.control.limits()
    motor.control.limits(acceleration=20000)
    await multitask(
        motor.run_target(normal[0], 90 * robot.front_attachment.ratio),
        robot.arc(-330,10)
    )
    motor.control.limits(*normal)
    await wait(500)
    await robot.front_attachment.run_to(70)
    await wait (100)
    await robot.front_attachment.run_to(120)
    
    # back up to mission END
    robot.hub.display.char('@')
    await robot.turn_to(0)
    await (robot.straight(-100))
    await (robot.front_attachment.run_to(120))
    await (robot.hub.speaker.beep(500, 300))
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
