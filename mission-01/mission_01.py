# mission_01.py  -- Drone Survey
# Attachment: FRONT motor, CUSTOM gear ratio.

from pybricks.tools import multitask, run_task, wait


START = (9.5, 151.7, 90)     # x, y (cm), facing north
END = (9.5, 162.1)


async def mission(robot):
    # robot is already at START, in blue launch area facing east
    # no attachments. Goal is just to push the red scan marker until the drone can say off the mat when the robot back away 

    await robot.straight(200)            # east 50 cm
    await wait(250)
    await robot.straight(-300)           # backup to show the drone is up in the air

   # robot is now at END


# Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    from navigation import check_location
    robot = Robot()
    robot.start_at(START)
    run_task(mission(robot))
    check_location(robot, END, "Mission 01 - Drone Survey END")   # did we end where END says?
