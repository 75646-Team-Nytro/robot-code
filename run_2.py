# run_2.py  (owned by the Mission Strategist)
# Trip plan: RED_HOME_NORTH -> Mission 03: Flip the Rock -> RED_HOME

from pybricks.tools import run_task, multitask, StopWatch
from nytro_robot import Robot
from navigation import go_to, check_location
from field import RED_HOME_NORTH, LEAVE_RED_NORTH, RED_END
import mission_03

robot = Robot()
robot.start_at(mission_03.START)        # robot in home w/o jig, facing north

async def main():
    timer = StopWatch()
    # Mission 03 starts with a custom location inside the red launch area without a jig.
    robot.location = mission_03.START
    # ---- Mission 3: Flip the Rock ----
    await mission_03.mission(robot)
    check_location(robot, mission_03.END, "Mission 3 END")
    robot.location = mission_03.END

    # ---- ADD MORE MISIONS HERE ----
 
 
    # ---- Go home: pick where this run ends ----
    #await go_to(robot, [RED_END])        # over to the red launch area
    seconds = timer.time() / 1000
    minutes = int(seconds // 60)
    seconds = seconds % 60
    print("**********************************************************************************************")
    print("* RUN_2 Run time: {}:{:04.1f}  ({} min {:.1f} s)".format(minutes, seconds, minutes, seconds))
    print("**********************************************************************************************")

run_task(main())
