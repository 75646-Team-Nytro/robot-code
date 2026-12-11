# mission_05.py  -- Reaching Roots
# Attachment: FRONT motor, CUSTOM gear ratio.

from pybricks.tools import multitask, run_task

START = (80, 160, 0)     # x, y (cm), facing north
END = (85, 160, 0)


async def mission(robot):
    # robot is already at START, facing north
    robot.front_attachment.set_ratio(robot.CUSTOM_GEAR_RATIO)
    await robot.front_attachment.run_to(0)          # attachment was raised for travel: lower to 0

    await robot.straight(100)            # north 10 cm, to (90, 160)
    await robot.front_attachment.run_to(90)         # raise the attachment 0 -> 90 degrees

    # back up 5 cm to END while lowering the attachment, at the same time
    await multitask(
        robot.straight(-50),
        robot.front_attachment.run_to(0),
    )
    # robot is now at END


# Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    from navigation import check_location
    robot = Robot()
    robot.start_at(START)
    run_task(mission(robot))
    check_location(robot, END, "Mission 5 END")   # did we end where END says?
