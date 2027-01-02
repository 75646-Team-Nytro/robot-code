# run_3.py  (owned by the Mission Strategist)
# Trip plan: RED_HOME_NORTH 
#               -> RED_HOME_LAUNCH 
#               -> Mission 06: Reaching Roots 
#               -> Mission 09: Research Platform
#               -> Mission 05: Leafcutter Frenzy
#               -> BLUE_END
# Attachment: Mission 06 & 09 combo in Front
from pybricks.tools import run_task, multitask, wait, StopWatch
from nytro_robot import Robot
from navigation import go_to, find_line, follow_line_until_turn, check_location
from field import *
import mission_05
import mission_09
import mission_06
import mission_07

robot = Robot()
robot.settings(turn_rate=100, turn_acceleration=400) #defaults are 201, 905
# Default Settings
settings = robot.settings()
print_settings = False
if print_settings:
    print('Default Settings')
    print(settings[0], ': straight speed')
    print(settings[1], ': straight acceleration')
    print(settings[2], ': turn rate')
    print(settings[3], ': turn acceleration')

robot.start_at(RED_HOME_NORTH)        # robot in red home without jig, facing north
robot.front_attachment.set_ratio(robot.CUSTOM_GEAR_RATIO)   # Mission 5's front attachment


async def main():
    timer = StopWatch()
    # ---- Find 0 for front attachment: lower to the ground (0) ----
    await robot.front_attachment.home()
    # ---- rear attachment not used
    # await robot.rear_attachment.home()

    # ---- Leave the jig: EXACTLY 20 cm straight north, no turning,
    #      raising both attachments on the way if needed ----
    await multitask(
        go_to(robot, LEAVE_RED_NORTH),
        #robot.front_attachment.raise_up(),  # Leave down if misson_05 is first
    )

    # ---- Mission 5: Reaching Roots ----
    await go_to(robot, mission_05.START)
    check_location(robot, mission_05.START, "Mission 5 START")
    await mission_05.mission(robot)
    await robot.front_attachment.home()
    await (robot.front_attachment.run_to(120))
    check_location(robot, mission_05.END, "Mission 5 END")
    robot.location = mission_05.END

    # ---- Mission 9: raise the platform ----
    await multitask(
        #robot.front_attachment.raise_up(),
        go_to(robot, [mission_09.START]),
    )
    check_location(robot, mission_09.START, "Mission 9 START")
    await mission_09.mission(robot)
    check_location(robot, mission_09.END, "Mission 9 END")
    go_to(robot, [mission_09.END])

    # ---- Mission 6: Leafcutter Frenzy ----
    robot.start_at(mission_09.END)        # REMOVE AFTER VALIDATING GO_TO
    # await go_to(robot, (91.5, 88.5, 135))
    await go_to(robot, (91.5, 83.5, 145))
    # Arcs keep the 35 cm robot clear of the center model -- don't straighten them
    await robot.arc(360, 65)

    await go_to(robot, mission_06.START, allow_backward=True)
    check_location(robot, mission_06.START, "Mission 6 START")
    await mission_06.mission(robot)
    check_location(robot, mission_06.END, "Mission 6 END")
    
    # ---- Mission 7: HumongusFungus ----
    robot.start_at(mission_06.END) 
    await go_to(robot, mission_07.START, allow_backward=True)
    check_location(robot, mission_07.START, "Mission 7 START")
    await robot.front_attachment.home()
    await mission_07.mission(robot)
    check_location(robot, mission_06.END, "Mission 7 END")

  
    # ---- Go home: pick where this run ends ----
    await go_to(robot, (29, 8.5), allow_backward=True)   # BLUE_HOME
    seconds = timer.time() / 1000
    minutes = int(seconds // 60)
    seconds = seconds % 60
    print("**********************************************************************************************")
    print("* RUN_3 Run time: {}:{:04.1f}  ({} min {:.1f} s)".format(minutes, seconds, minutes, seconds))
    print("**********************************************************************************************")
    
   

run_task(main())
