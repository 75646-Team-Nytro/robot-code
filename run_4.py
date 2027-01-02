# run_4.py  (owned by the Mission Strategist)
# Trip plan: BLUE_HOME_EAST -> Mission 15: Biocentric Architecture
from pybricks.tools import run_task, multitask, StopWatch
from mission_15 import mission_15

async def main():
    timer = StopWatch()
    await mission_15()
    seconds = timer.time() / 1000
    minutes = int(seconds // 60)
    seconds = seconds % 60
    print("**********************************************************************************************")
    print("* RUN_4 Run time: {}:{:04.1f}  ({} min {:.1f} s)".format(minutes, seconds, minutes, seconds))
    print("**********************************************************************************************")

    
run_task(main())
print('Run 4 is complete')
