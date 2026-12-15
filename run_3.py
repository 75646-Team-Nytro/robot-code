# run_3.py  (owned by the Mission Strategist)
# Trip plan: RED_HOME_NORTH 
#               -> RED_HOME_LAUNCH 
#               -> Mission 06: Reaching Roots 
#               -> Mission 09: Research Platform
#               -> Mission 05: Leafcutter Frenzy
#               -> BLUE_END
# Attachment: Mission 06 & 09 combo in Front
from pybricks.tools import run_task, multitask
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
    raise SystemExit
    await mission_09.mission(robot)
    check_location(robot, mission_09.END, "Mission 9 END")
    robot.location = mission_09.END

    # ---- Mission 6: Leafcutter Frenzy ----
    await go_to(robot, [mission_06.START])
    check_location(robot, mission_06.START, "Mission 6 START")
    await mission_06.mission(robot)
    check_location(robot, mission_06.END, "Mission 6 END")
    robot.location = mission_06.END
    '''
    #Skipping the line following
    # ---- Find the black line and follow it to the bend ----
    await find_line(robot, toward=LINE_GOAL)
    await follow_line_until_turn(robot, robot.left_color_sensor)
    robot.location = LINE_TURN
    '''
    # ---- Go home: pick where this run ends ----
    await go_to(robot, [BLUE_END])     # back to the blue launch area
    

run_task(main())
