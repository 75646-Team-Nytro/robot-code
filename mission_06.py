# mission_06.py  -- Leafcutter Frenzy
# Attachment: Built into the REAR of the robot.

from pybricks.tools import run_task, wait
from navigation import check_location


START = (80, 73.5, 227)    # x, y (cm), facing southwest (227)
END =   (88, 67, 227)         # back where we started


async def mission(robot):
    robot.settings(straight_speed=120)
    print("backup 120")
    await robot.straight(-120)
    robot.settings(straight_speed=60)
    await robot.straight(-105)    
    await wait(2000)
    robot.settings(straight_speed=120)
    print("forward 120")
    await robot.straight(120) 
    check_location(robot, END, "Mission 6 END")


    # Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    from navigation import check_location
    robot = Robot()
    robot.start_at(START)
    run_task(mission(robot))
    check_location(robot, END, "Mission 6 END") 
