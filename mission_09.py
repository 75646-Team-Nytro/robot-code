# mission_09.py  -- raise the platform
# Attachment: front (passive, the motor does not move).

from pybricks.tools import wait, run_task

START = (65, 142.5, 0)     # x, y (cm), facing north68, 200-59
END = (70, 142, 0)       # CHECK: see note below


async def mission(robot):
    # move forward to raise the platform
    await wait(1000)
    robot.settings(straight_acceleration=1000, straight_speed=175)
    await robot.straight(242)
    # give the tree time to settle
    await wait(1000)
    # mission complete. back up and get ready for the next mission
    await robot.straight(-160)
    # The front attachment does not move here: it stays raised, out of the way.
    # NOTE: forward 310 mm, back 440 mm = ends 130 mm SOUTH of START,
    # unless the model stopped the robot. Fix the code or the END.


# Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    from navigation import check_location
    robot = Robot()
    robot.start_at(START)
    run_task(mission(robot))
    check_location(robot, END, "Mission 9 END")   # did we end where END says?
    ########################################################################
    # NOTE: check_location for mission_09 is not expected to work because
    #       The robot will spin it's wheels to get the platform to the top
    #       This causes the internal tracking to be off 
    ########################################################################
