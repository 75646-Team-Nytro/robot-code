# run_1.py  (owned by the Mission Strategist)
# Trip plan: RED_HOME_EAST -> Mission 01: Drone Survey -> RED_HOME_NORTH

from pybricks.tools import run_task, multitask, StopWatch
from nytro_robot import Robot
from navigation import go_to, find_line, follow_line_until_turn, check_location
from field import RED_HOME_EAST, LEAVE_RED_EAST, RED_END
import mission_01

robot = Robot()
robot.start_at(RED_HOME_EAST)        # robot in the jig, facing east
# Decide what to do do with any attachments
# robot.front_attachment.set_ratio(robot.CUSTOM_GEAR_RATIO)   # Uncomment if you need to use the custom gear ratio
# Do we need a function that sets the motor/attachment angle to 0?


async def main():
    timer = StopWatch()
    # Mission 01 starts directly from the RED_HOME_EAST (Jig) corrdinate.
    robot.location = mission_01.START
    # ---- Mission 1: Drone Survey ----
    if mission_01.START == RED_HOME_EAST:
        await mission_01.mission(robot)
    else:
        print('WARNING: Expected mission to start at RED_HOME_START (', RED_HOME_EAST, ').')
        print('         Actual mission start location from mission.START (', mission_01.START, ').')
        await mission_01.mission(robot)
    check_location(robot, mission_01.END, "Mission 1 END")
    robot.location = mission_01.END

    # ---- ADD MORE MISIONS HERE ----
    


    # ---- Go home:  ----
    # Robot ends ast home so there is no need to call await go_to(robot, [RED_END])
    seconds = timer.time() / 1000
    minutes = int(seconds // 60)
    seconds = seconds % 60
    print("**********************************************************************************************")
    print("* RUN_1 Run time: {}:{:04.1f}  ({} min {:.1f} s)".format(minutes, seconds, minutes, seconds))
    print("**********************************************************************************************")



run_task(main())
