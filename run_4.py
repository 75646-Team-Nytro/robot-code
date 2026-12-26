# run_4.py  (owned by the Mission Strategist)
# Trip plan: BLUE_HOME_EAST -> Mission 15: Biocentric Architecture
from pybricks.tools import run_task, multitask
from mission_15 import mission_15

async def main():
    await mission_15()
    
run_task(main())
print('Run 4 is complete')
