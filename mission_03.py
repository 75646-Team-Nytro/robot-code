# mission_01.py  -- Drone Survey
# Attachment: FRONT motor, CUSTOM gear ratio.

from pybricks.tools import multitask, run_task, wait, StopWatch
from field import RED_HOME_EAST

# mission_01 can only start at RED_HOME_EAST
START = RED_HOME_EAST     # x, y (cm), facing east
END = RED_HOME_EAST


async def mission(robot):
    timer = StopWatch()
    # robot is already at START, in red launch area facing east
    # no attachments. Goal is just to push the red scan marker until the drone can say off the mat when the robot back away 

    robot.settings(straight_speed=100)  # Slower speed in mm/s (try 80 to 150)    
    await robot.straight(365)
    robot.settings(straight_speed=100)  # Slower speed in mm/s (try 80 to 150)
    await robot.straight(-150)

  
 
    #################################
    # Mission Timer
    #################################
    seconds = timer.time() / 1000
    minutes = int(seconds // 60)
    seconds = seconds % 60
    print("*************************************")
    print("Run time: {}:{:04.1f}  ({} min {:.1f} s)".format(minutes, seconds, minutes, seconds))
    print("*************************************")
    # END OF MISSION 


# Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    from navigation import check_location
    print("**mission_01 is being run in stand-alone mode**")
    robot = Robot()
    robot.start_at(START)
    run_task(mission(robot))

