# run_5.py  (owned by the Mission Strategist)
# Trip plan: BLUE_HOME_NORTH 
#               -> BLUE_HOME_LAUNCH 
#               -> Mission 13: Keystone Species 
#               -> BLUE_END
# Attachment: Mission 13 Seed Delivery in Front
from pybricks.tools import run_task, multitask, wait, StopWatch
from nytro_robot import Robot
from navigation import go_to, find_line, follow_line_until_turn, check_location
from field import *
import mission_13

# run_4.py  (owned by the Mission Strategist)
# Trip plan: BLUE_HOME_EAST -> Mission 13: Keystone Species

async def main():
    timer = StopWatch()
    await mission_13
    seconds = timer.time() / 1000
    minutes = int(seconds // 60)
    seconds = seconds % 60
    print("**********************************************************************************************")
    print("* RUN_5 Run time: {}:{:04.1f}  ({} min {:.1f} s)".format(minutes, seconds, minutes, seconds))
    print("**********************************************************************************************")

    
run_task(main())
print("Run 5 is complete")
