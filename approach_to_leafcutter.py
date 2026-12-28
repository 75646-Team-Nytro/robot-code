# mission_09.py  -- raise the platform
# Attachment: front (passive, the motor does not move).

from pybricks.tools import wait, run_task

START = (65, 143, 0)     # x, y (cm), facing north68, 200-59
END = (70, 142, 0)       # CHECK: see note below


async def mission(robot):
    await robot.arc(410, 65)
    await robot.arc(-227, -60)# this is where we need to fix it
    await go_to(robot, mission_06.START, allow_backward=True)
    check_location(robot, mission_06.START, "Mission 6 START")
    await mission_06.mission(robot)
    check_location(robot, mission_06.END, "Mission 6 END")
    raise SystemExit
    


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
