# run_1.py  (owned by the Mission Strategist)
# Trip plan: BLUE_HOME_NORTH -> Mission 6 -> follow line -> Mission 9
#            -> Mission 5 -> RED_END

from pybricks.tools import run_task, multitask
from nytro_robot import Robot
from navigation import go_to, find_line, follow_line_until_turn, check_location
from field import BLUE_HOME_NORTH, LEAVE_BLUE_NORTH, BLUE_END, RED_END, LINE_GOAL, LINE_TURN
import mission_06
import mission_09
import mission_05

robot = Robot()
robot.start_at(BLUE_HOME_NORTH)        # robot in the jig, facing north
robot.front_attachment.set_ratio(robot.CUSTOM_GEAR_RATIO)   # Mission 5's front attachment


async def main():
    # ---- Find 0 for both attachments: lower each one to the ground ----
    await robot.front_attachment.home()
    await robot.rear_attachment.home()

    # ---- Leave the jig: EXACTLY 20 cm straight north, no turning,
    #      raising both attachments on the way ----
    await multitask(
        robot.straight(200),
        robot.front_attachment.raise_up(),
        robot.rear_attachment.raise_up(),
    )
    robot.location = LEAVE_BLUE_NORTH

    # ---- Mission 6: Leafcutter Frenzy ----
    await go_to(robot, [mission_06.START])
    check_location(robot, mission_06.START, "Mission 6 START")
    await mission_06.mission(robot)
    check_location(robot, mission_06.END, "Mission 6 END")
    robot.location = mission_06.END

    # ---- Find the black line and follow it to the bend ----
    await find_line(robot, toward=LINE_GOAL)
    await follow_line_until_turn(robot, robot.left_color_sensor)
    robot.location = LINE_TURN

    # ---- Mission 9: raise the platform ----
    await go_to(robot, [mission_09.START])
    check_location(robot, mission_09.START, "Mission 9 START")
    await mission_09.mission(robot)
    check_location(robot, mission_09.END, "Mission 9 END")
    robot.location = mission_09.END

    # ---- Mission 5: Reaching Roots ----
    await go_to(robot, [mission_05.START])
    check_location(robot, mission_05.START, "Mission 5 START")
    await mission_05.mission(robot)
    check_location(robot, mission_05.END, "Mission 5 END")
    robot.location = mission_05.END

    # ---- Go home: pick where this run ends ----
    # await go_to(robot, [BLUE_END])     # back to the blue launch area
    await go_to(robot, [RED_END])        # over to the red launch area


run_task(main())
