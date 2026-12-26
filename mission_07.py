# mission_05.py  -- Reaching Roots
# Attachment: FRONT motor, CUSTOM gear ratio.

from pybricks.tools import multitask, run_task, wait
from navigation import go_to
###################################################
#  Mission 07: Humongus Fungus Code
###################################################
START = (70,40,0)     # x, y (cm), facing north
END = (60, 40, 0)
ARM_SLACK = 0
async def mission(robot):
    # MISSION_7_HUMONOUS_FUNGUS
    # move hook under mission and lift  up
    await robot.straight(40),  # move forward 4cm
    await robot.front_attachment.run_to(25 + ARM_SLACK), #raise the attachment to 25degree mark
    
    # Backup to activate the mission
    await robot.straight(-75)
    await wait(500)
    # Move forward and drop the attachment to the ground
    await robot.straight(75),
    await robot.front_attachment.run_to(0), #raise the attachment to 25degree mark
    
    # Clear the mission
    await go_to(robot, END, allow_backward=True)
    
###################################################
#  Mission 07: Humongus Fungus Code END
###################################################


# Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    from navigation import check_location
    robot = Robot()
    robot.front_attachment.home()
    robot.start_at(START)
    run_task(mission(robot))
    robot.front_attachment.run_to(0)
    check_location(robot, END, "Mission 7 END")   # did we end where END says?
