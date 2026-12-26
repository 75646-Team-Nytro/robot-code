# mission_03.py  -- Flip the Rock
# Attachment: Passive, on the front, no motor

from pybricks.tools import multitask, run_task, wait, StopWatch
from field import NORTH, RED_HOME_NORTH
# mission_03 can only start at in RED_HOME custom location
START = (9, 190.7, NORTH)     # x, y (cm), facing north
END = (9, 190.7, NORTH)

async def mission(robot):
    timer = StopWatch()
    # robot is already at START, in red launch area facing north
    # passive attachments. Goal is just to push the liftarm (beam) through the middle of the mission to drop the Research Flag 

    robot.settings(65)  # Straight Speed of 40 mm/s is 13%, 80mm/s to 150mm/s is 26% to 49%)
    await robot.straight(210)                # North 21cm
    await wait(250)
    await robot.straight(-210)                # North 21cm
    # robot is now at END
    #################################
    # Mission Timer
    #################################
    seconds = timer.time() / 1000
    minutes = int(seconds // 60)
    seconds = seconds % 60
    print("*************************************")
    print("Run time: {}:{:04.1f}  ({} min {:.1f} s)".format(minutes, seconds, minutes, seconds))
    print("*************************************")
    


# Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    from navigation import check_location
    robot = Robot()
    print('straight speed, straight acceleration, turn rate, turn acceleration -', robot.settings())
    robot.start_at(START)
    run_task(mission(robot))
    check_location(robot, END, "Mission 03 - Flip the Rock END")   # did we end where END says?
    print('straight speed, straight acceleration, turn rate, turn acceleration -', robot.settings())


