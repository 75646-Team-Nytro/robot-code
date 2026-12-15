# run_3.py  (owned by the Mission Strategist)
# Trip plan: RED_HOME_NORTH 
#               -> RED_HOME_LAUNCH 
#               -> Mission 06: Reaching Roots 
#               -> Mission 09: Research Platform
#               -> Mission 05: Leafcutter Frenzy
#               -> BLUE_END
# Attachment: Mission 06 & 09 combo in Front
from pybricks.tools import run_task, multitask, wait
from nytro_robot import Robot
from navigation import go_to, find_line, follow_line_until_turn, check_location
from field import *
import mission_05
import mission_09
import mission_06

robot = Robot()
#robot.settings(turn_rate=100, turn_acceleration=400) #defaults are 201, 905
# Default Settings
settings = robot.settings()
print('Default Settings')
print(settings[0], ': straight speed')
print(settings[1], ': straight acceleration')
print(settings[2], ': turn rate')
print(settings[3], ': turn acceleration')
 
robot.start_at(RED_HOME_NORTH)        # robot in the jig, facing north
robot.front_attachment.set_ratio(robot.CUSTOM_GEAR_RATIO)   # Mission 5's front attachment


async def main():
    '''
    # ---- Find 0 for front attachment: lower to the ground (0) ----
    await robot.front_attachment.home()
    # ---- rear attachment not used
    # await robot.rear_attachment.home()

    # ---- Leave the jig: EXACTLY 20 cm straight north, no turning,
    #      raising both attachments on the way if needed ----
    await multitask(
        go_to(robot, LEAVE_RED_NORTH),
        #robot.front_attachment.raise_up(),
    )


    # ---- Mission 5: Reaching Roots ----
    await go_to(robot, mission_05.START)
    check_location(robot, mission_05.START, "Mission 5 START")
    await mission_05.mission(robot)
    check_location(robot, mission_05.END, "Mission 5 END")
    robot.location = mission_05.END


    # ---- Mission 9: raise the platform ----
    await multitask(
        robot.front_attachment.raise_up(),
        go_to(robot, [mission_09.START]),
    )

    check_location(robot, mission_09.START, "Mission 9 START")
    await mission_09.mission(robot)
    check_location(robot, mission_09.END, "Mission 9 END")
    robot.location = mission_09.END
    '''
    # ---- Mission 6: Leafcutter Frenzy ----
    #  The code to move from Mission 9 to mission 6 is custom
    # GO_TO MISSION 6
    # Go around the seeds of renewal
    robot.start_at(mission_09.END)        # REMOVE AFTER VALIDATING GO_TO
    check_location(robot, mission_09.END, "Mission 9 END")
    waypoint_1 = (91.5, 88.5, 135)
    await go_to(robot, (waypoint_1))
    check_location(robot, waypoint_1, "Waypoint_1")
    xarc = 110
    xangle = 30
    forward = 350
    xarc2 = -250
    xangle2 = -75`
    await robot.arc(xarc, angle=xangle)
    await robot.straight(forward)
    await robot.arc(xarc2, angle=xangle2)
    '''
    
    check_location(robot, (79, 132.5, 42.4), 'Checkpoint #1')
    raise SystemExit
    
    #################################################
    robot.start_at((79.0, 132.5, 43.9))  
    # Each step: move BY (north cm, west cm) from where the robot is now.
    # Minus north = south, minus west = east.
    await robot.move(12, -13)          # 12 north, 13 east
    await robot.turn_to(155)
    
    await robot.move(-33, -13.5)       # 33 south, 13.5 east
    await robot.turn_to(90)            # face east
    await robot.move(-3.5, -34)        # 3.5 south, 34 east
    await robot.turn_to(180)           # face south
    robot.settings(straight_speed=120)
    
    # Drive a backward curve to complete Frenzy Leaves
    await robot.arc(-700, angle=-48)
    # Move forward to clear the mission


    ############### original code
    #await go_to(robot, [mission_06.START])
    #check_location(robot, mission_06.START, "Mission 6 START")
    #await mission_06.mission(robot)
    #check_location(robot, mission_06.END, "Mission 6 END")
    #robot.location = mission_06.END
    ###################  end original code
 

    # ---- Go home: pick where this run ends ----
    await go_to(robot, [BLUE_END])     # back to the blue launch area
    '''
    

run_task(main())
