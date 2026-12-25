# mission_01.py  -- Drone Survey
# Attachment: FRONT motor, CUSTOM gear ratio.

from pybricks.tools import multitask, run_task, wait, StopWatch
from field import RED_HOME_EAST
# mission_01 can only start at RED_HOME_EAST
START = RED_HOME_EAST     # x, y (cm), facing east
END = RED_HOME_EAST


async def mission(robot):
    timer = StopWatch()
    # robot is already at START, in red launch area facing east
    # no attachments. Goal is just to push the red scan marker until the drone can say off the mat when the robot back away 

    await robot.straight(500)            # east 50 cm
    await wait(250)
    await robot.straight(-500)           # backup to show the drone is up in the air

    #################################
    # Mission Timer
    #################################
    seconds = timer.time() / 1000
    minutes = int(seconds // 60)
    seconds = seconds % 60
    print("*************************************")
    print("Run time: {}:{:04.1f}  ({} min {:.1f} s)".format(minutes, seconds, minutes, seconds))
    print("*************************************")
    

   # robot is now at END


# Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    from navigation import check_location
    robot = Robot()
    robot.start_at(START)
    run_task(mission(robot))
    check_location(robot, END, "Mission 01 - Drone Survey END")   # did we end where END says?
