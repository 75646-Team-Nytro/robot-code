# mission_06.py  -- Leafcutter Frenzy
# Attachment: on the REAR of the robot.

from pybricks.tools import run_task

START = (92, 65.8, 235)  # x, y (cm), facing southwest (235)
END = (92, 65.8, 235)    # back where we started


async def mission(robot):
    # robot is already at START, facing southwest
    robot.set_speed(33)              # 1/3 speed
    await robot.straight(-183)       # back up 18.3 cm (northeast) to (102.5, 50.87)
    robot.set_speed(100)
    await robot.straight(183)        # forward 18.3 cm, back to END
    # robot is now at END


# Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    from navigation import check_location
    robot = Robot()
    robot.start_at(START)
    run_task(mission(robot))
    check_location(robot, END, "Mission 6 END")   # did we end where END says?
