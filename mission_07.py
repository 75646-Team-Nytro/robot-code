# mission_07.py  -- Humongous Fungus
# Attachment: FRONT motor (lift hook). Gear ratio: TEAM TO CONFIRM, see LIFT_ANGLE.
# Converted from mission_07_humonous_fungus.py so a run file can use it.

from pybricks.tools import run_task, wait

# START comes from the original program, which left from about (10, 9.4).
# field.py now has blue home at (9, 13). From there, the same drive ends at
# (69.3, 44.4). MEASURE the real spot on the mat (drive-axle midpoint).
START = (70.3, 40.8, 0)      # x, y (cm), facing north
END = (12.5, 19.6, 340)      # worked out from START and the moves below

# How far the hook lifts, in ATTACHMENT degrees (0 = on the ground).
# The original turned the motor BASIC_GEAR_RATIO * 25. That lifts the hook:
#   25 degrees if the BASIC gears were on the robot
#   18 degrees if the CUSTOM gears were on the robot
# TEST THIS on the robot with the attachment the run will use.
LIFT_ANGLE = 25


async def mission(robot):
    # robot is already at START, facing north, with the hook on the ground (0)
    # move hook under mission and lift up
    await robot.straight(40)
    await robot.front_attachment.run_to(LIFT_ANGLE, speed=93)
    # back up to activate mission
    await robot.straight(-75)
    await wait(500)
    # move forward and drop the hook to the ground
    await robot.straight(40)
    await robot.front_attachment.run_to(0, speed=140)
    # move away from mission, back toward blue home
    await robot.turn_to(340)
    await robot.straight(-620)
    # robot is now at END


# Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    from navigation import check_location
    robot = Robot()
    # CUSTOM gears on the robot? Remove the # from the next line:
    # robot.front_attachment.set_ratio(robot.CUSTOM_GEAR_RATIO)
    run_task(robot.front_attachment.home())
    robot.start_at(START)
    run_task(mission(robot))
    check_location(robot, END, "Mission 7 END")   # did we end where END says?
